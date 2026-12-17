import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from runner import coordinator, worker
from runner.jobqueue import JobQueue

PY = sys.executable


def serve(tmp_path, tasks, attempts=2):
  q = JobQueue(tmp_path / "jobs.db", lease_sec=30, max_attempts=attempts)
  q.add("r1", tasks, commit="abc", model="m")
  server = coordinator.make_server(q, port=0)
  threading.Thread(target=server.serve_forever, daemon=True).start()
  return q, f"http://127.0.0.1:{server.server_address[1]}"


def test_two_workers_finish_every_job(tmp_path):
  q, url = serve(tmp_path, ["a", "b", "c", "d"])
  cmd = [PY, "-c", "import os, sys; os.makedirs(sys.argv[1])", "{out}"]
  ws = [threading.Thread(target=worker.work, args=(url, f"w{i}", cmd, tmp_path / "out"))
        for i in range(2)]
  for w in ws: w.start()
  for w in ws: w.join(60)
  assert q.status() == {"done": 4}
  assert [t for t, _ in q.results("r1")] == ["a", "b", "c", "d"]
  assert all(Path(r).is_dir() for _, r in q.results("r1"))


def test_a_failing_job_is_retried_then_failed(tmp_path):
  q, url = serve(tmp_path, ["a"], attempts=2)
  worker.work(url, "w1", [PY, "-c", "raise SystemExit(3)"], tmp_path / "out")
  assert q.status() == {"failed": 1}


def test_task_and_out_are_filled_in(tmp_path):
  q, url = serve(tmp_path, ["alpha"])
  cmd = [PY, "-c", "import os, sys; os.makedirs(sys.argv[2]); open(sys.argv[2] + '/t', 'w').write(sys.argv[1])",
         "{task}", "{out}"]
  worker.work(url, "w1", cmd, tmp_path / "out")
  [(task, out)] = q.results("r1")
  assert (Path(out) / "t").read_text() == "alpha"
