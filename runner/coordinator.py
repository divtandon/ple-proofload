"""HTTP front for the job queue: workers lease, heartbeat and report over it.

Usage:
  python -m runner.coordinator add DB RUN COMMIT MODEL TASK [TASK ...]
  python -m runner.coordinator serve DB [PORT]
  python -m runner.coordinator status DB [RUN]
"""
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from runner.jobqueue import JobQueue


def make_server(queue, port=8800, host="127.0.0.1"):
  lock = threading.Lock()  # one SQLite connection, many request threads

  class Handler(BaseHTTPRequestHandler):

    def _send(self, code, body):
      data = json.dumps(body).encode()
      self.send_response(code)
      self.send_header("Content-Type", "application/json")
      self.send_header("Content-Length", str(len(data)))
      self.end_headers()
      self.wfile.write(data)

    def do_GET(self):
      if self.path == "/status":
        with lock:
          return self._send(200, queue.status())
      self._send(404, {"error": "not found"})

    def do_POST(self):
      try:
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        with lock:
          if self.path == "/lease":
            return self._send(200, {"job": queue.lease(body["worker"]), "status": queue.status()})
          if self.path == "/heartbeat":
            return self._send(200, {"ok": queue.heartbeat(body["id"], body["worker"])})
          if self.path == "/complete":
            return self._send(200, {"ok": queue.complete(body["id"], body["worker"], body["result"])})
          if self.path == "/release":
            return self._send(200, {"ok": queue.release(body["id"], body["worker"], body.get("note", ""))})
        self._send(404, {"error": "not found"})
      except (KeyError, ValueError) as e:
        self._send(400, {"error": str(e)})

    def log_message(self, *args):
      pass

  return ThreadingHTTPServer((host, port), Handler)


def main(argv):
  cmd, db = argv[0], argv[1]
  q = JobQueue(db)
  if cmd == "add":
    run, commit, model, *tasks = argv[2:]
    q.add(run, tasks, commit, model)
    print(q.status(run))
  elif cmd == "serve":
    server = make_server(q, int(argv[2]) if len(argv) > 2 else 8800)
    print(f"coordinator on {server.server_address}", flush=True)
    server.serve_forever()
  elif cmd == "status":
    print(q.status(argv[2] if len(argv) > 2 else None))
    for task, result in q.results(argv[2]) if len(argv) > 2 else []:
      print(task, result)


if __name__ == "__main__":
  main(sys.argv[1:])
