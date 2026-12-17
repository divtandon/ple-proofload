"""Leases jobs from the coordinator and runs each one, heartbeating meanwhile.

Usage:
  python -m runner.worker URL NAME OUT_DIR -- CMD...   ({task} and {out} are filled in)
e.g. -- uv run -q python eval/run.py ENTRY --tasks {task} --out {out} --no-export
"""
import json
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

POLL_SEC = 5


def call(url, path, body=None):
  data = json.dumps(body).encode() if body is not None else None
  req = urllib.request.Request(url + path, data=data, headers={"Content-Type": "application/json"})
  with urllib.request.urlopen(req, timeout=30) as r:
    return json.loads(r.read())


def run_job(url, name, job, cmd, out_root, heartbeat_sec):
  out = Path(out_root) / job["run"] / f"{job['task']}-{job['id']}-{name}"
  args = [a.replace("{task}", job["task"]).replace("{out}", str(out)) for a in cmd]
  stop = threading.Event()

  def beat():
    while not stop.wait(heartbeat_sec):
      try:
        if not call(url, "/heartbeat", {"id": job["id"], "worker": name})["ok"]:
          return  # lease lost: someone else has the job now
      except OSError:
        pass  # coordinator restarting: keep trying until the lease lapses

  threading.Thread(target=beat, daemon=True).start()
  try:
    code = subprocess.call(args, stdin=subprocess.DEVNULL)
  finally:
    stop.set()
  body = {"id": job["id"], "worker": name}
  if code == 0 and out.exists():
    return call(url, "/complete", {**body, "result": str(out)})["ok"]
  call(url, "/release", {**body, "note": f"exit code {code}"})
  return False


def work(url, name, cmd, out_root, heartbeat_sec=20):
  """Runs jobs until none are queued or leased by anyone."""
  while True:
    reply = call(url, "/lease", {"worker": name})
    job = reply["job"]
    if job:
      ok = run_job(url, name, job, cmd, out_root, heartbeat_sec)
      print(f"{name}: {job['task']} {'done' if ok else 'not accepted'}", flush=True)
    elif not ({"queued", "leased"} & reply["status"].keys()):
      return
    else:
      time.sleep(POLL_SEC)  # others hold leases that may still lapse back to us


if __name__ == "__main__":
  i = sys.argv.index("--")
  url, name, out_root = sys.argv[1:i]
  work(url, name, sys.argv[i + 1:], out_root)
