import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from runner.jobqueue import JobQueue

LEASE = 60


def queue(tmp_path, tasks=("a", "b"), attempts=2):
  q = JobQueue(tmp_path / "jobs.db", lease_sec=LEASE, max_attempts=attempts)
  q.add("run1", list(tasks), commit="abc1234", model="gemma")
  return q


def test_each_job_goes_to_one_worker(tmp_path):
  q = queue(tmp_path)
  a, b = q.lease("w1", now=0), q.lease("w2", now=0)
  assert {a["task"], b["task"]} == {"a", "b"}
  assert q.lease("w3", now=0) is None


def test_job_records_commit_and_model(tmp_path):
  job = queue(tmp_path).lease("w1", now=0)
  assert (job["commit"], job["model"], job["run"]) == ("abc1234", "gemma", "run1")


def test_missed_heartbeat_puts_the_job_back(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  assert q.lease("w2", now=LEASE - 1) is None
  again = q.lease("w2", now=LEASE + 1)
  assert again["task"] == "a" and again["id"] == job["id"]


def test_heartbeat_keeps_the_lease(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  assert q.heartbeat(job["id"], "w1", now=LEASE - 5)
  assert q.lease("w2", now=LEASE + 1) is None


def test_heartbeat_from_another_worker_is_refused(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  assert not q.heartbeat(job["id"], "w2", now=1)


def test_result_accepted_once_from_the_lease_holder(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  assert not q.complete(job["id"], "w2", "/runs/x", now=1)
  assert q.complete(job["id"], "w1", "/runs/x", now=1)
  assert not q.complete(job["id"], "w1", "/runs/y", now=2)
  assert q.status() == {"done": 1}


def test_late_result_after_reassignment_is_refused(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  q.lease("w2", now=LEASE + 1)
  assert not q.complete(job["id"], "w1", "/runs/late", now=LEASE + 2)
  assert q.complete(job["id"], "w2", "/runs/ok", now=LEASE + 3)


def test_job_fails_after_max_attempts(tmp_path):
  q = queue(tmp_path, tasks=["a"], attempts=2)
  q.lease("w1", now=0)
  q.lease("w2", now=LEASE + 1)
  assert q.lease("w3", now=3 * LEASE) is None
  assert q.status() == {"failed": 1}


def test_worker_can_give_a_job_back(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  assert q.release(job["id"], "w1", "docker build failed", now=1)
  assert q.lease("w2", now=2)["task"] == "a"


def test_state_survives_a_restart(tmp_path):
  q = queue(tmp_path)
  job = q.lease("w1", now=0)
  q2 = JobQueue(tmp_path / "jobs.db", lease_sec=LEASE, max_attempts=2)
  assert q2.complete(job["id"], "w1", "/runs/x", now=1)
  assert q2.lease("w2", now=1)["task"] != job["task"]


def test_results_lists_done_jobs(tmp_path):
  q = queue(tmp_path, tasks=["a"])
  job = q.lease("w1", now=0)
  q.complete(job["id"], "w1", "/runs/x", now=1)
  assert q.results("run1") == [("a", "/runs/x")]
