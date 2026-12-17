"""SQLite job queue for spreading eval tasks over workers.

A worker leases a job and must heartbeat before the lease runs out; a job whose
lease lapses goes back in the queue (or fails after max_attempts). A result is
accepted once, and only from the worker that holds the lease. State lives in
SQLite, so it survives a coordinator restart.
"""
import sqlite3
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
  id INTEGER PRIMARY KEY, run TEXT, task TEXT, commit_id TEXT, model TEXT,
  state TEXT DEFAULT 'queued',  -- queued, leased, done, failed
  worker TEXT, lease_until REAL, attempts INTEGER DEFAULT 0,
  result TEXT, note TEXT, UNIQUE (run, task));
"""


class JobQueue:

  def __init__(self, path, lease_sec=120, max_attempts=2):
    self.db = sqlite3.connect(path, isolation_level=None, check_same_thread=False)
    self.db.row_factory = sqlite3.Row
    self.db.executescript(SCHEMA)
    self.lease_sec, self.max_attempts = lease_sec, max_attempts

  def add(self, run, tasks, commit, model):
    with self.db:
      self.db.executemany(
          "INSERT OR IGNORE INTO jobs (run, task, commit_id, model) VALUES (?,?,?,?)",
          [(run, t, commit, model) for t in tasks])

  def _expire(self, now):
    self.db.execute(
        "UPDATE jobs SET state = CASE WHEN attempts >= ? THEN 'failed' ELSE 'queued' END,"
        " worker = NULL, note = 'lease expired' WHERE state = 'leased' AND lease_until < ?",
        (self.max_attempts, now))

  def lease(self, worker, now=None):
    """The next queued job for `worker`, as a dict, or None."""
    now = time.time() if now is None else now
    self.db.execute("BEGIN IMMEDIATE")  # one leaser at a time
    try:
      self._expire(now)
      row = self.db.execute(
          "SELECT * FROM jobs WHERE state = 'queued' ORDER BY id LIMIT 1").fetchone()
      if row:
        self.db.execute(
            "UPDATE jobs SET state = 'leased', worker = ?, lease_until = ?,"
            " attempts = attempts + 1 WHERE id = ?",
            (worker, now + self.lease_sec, row["id"]))
      self.db.execute("COMMIT")
    except BaseException:
      self.db.execute("ROLLBACK")
      raise
    if not row:
      return None
    return {"id": row["id"], "run": row["run"], "task": row["task"],
            "commit": row["commit_id"], "model": row["model"]}

  def _holder(self, job_id, worker, sql, args):
    cur = self.db.execute(
        sql + " WHERE id = ? AND worker = ? AND state = 'leased'", (*args, job_id, worker))
    return cur.rowcount == 1

  def heartbeat(self, job_id, worker, now=None):
    now = time.time() if now is None else now
    return self._holder(job_id, worker, "UPDATE jobs SET lease_until = ?",
                        (now + self.lease_sec,))

  def complete(self, job_id, worker, result, now=None):
    return self._holder(job_id, worker,
                        "UPDATE jobs SET state = 'done', result = ?, lease_until = NULL",
                        (result,))

  def release(self, job_id, worker, note, now=None):
    """Gives a job back (the worker hit an error); it fails after max_attempts."""
    return self._holder(
        job_id, worker,
        "UPDATE jobs SET state = CASE WHEN attempts >= ? THEN 'failed' ELSE 'queued' END,"
        " worker = NULL, note = ?", (self.max_attempts, note))

  def status(self, run=None):
    rows = self.db.execute(
        "SELECT state, COUNT(*) FROM jobs WHERE ? IS NULL OR run = ? GROUP BY state",
        (run, run))
    return {state: n for state, n in rows}

  def results(self, run):
    return [tuple(r) for r in self.db.execute(
        "SELECT task, result FROM jobs WHERE run = ? AND state = 'done' ORDER BY task", (run,))]
