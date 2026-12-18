# Setup notes

Problems hit while running the PLE kit locally, and the fixes.

## Windows: WSL 2 with Docker Desktop

**Judge unreachable.** `eval/run.py` treats WSL as Linux and checks the local judge at Docker's
bridge address (`172.17.0.1`). With Docker Desktop that address is inside Docker's VM, not WSL, so
the check fails even though the proxy listens on `0.0.0.0`.
Fix: set the judge explicitly to the host name Docker Desktop provides:

```
JUDGE_BASE_URL=http://host.docker.internal:4000/v1
JUDGE_API_KEY=<same as MODEL_PROXY_KEY>
JUDGE_MODEL=<model>-judge
```

**Docker not running after a restart.** `kit check` fails at `build` with a `dockerDesktopLinuxEngine`
pipe error. Start Docker Desktop and wait for `docker info` to answer.

**Docker crash while building a large task image.** Building an office-task image (about 17 GB)
ended with `rpc error: code = Unavailable`, and afterwards `docker` commands returned HTTP 500.
`docker desktop restart` fixed it; the partial build stayed in the build cache.

**Memory.** WSL defaults to half of RAM. The largest dev task needs about 16.25 GB, so
`%UserProfile%\.wslconfig` sets `memory=24GB`.

## Google Cloud and the local judge

- Gemini models on the trial returned `403 Access requires an eligible paid billing account` in
  on-and-off windows. Upgrading to a paid billing account fixed it, but access stayed intermittent
  for part of an hour; wait for several successful calls in a row before starting a run.
- Gemma 4 26B, gpt-oss 120B and GLM 5.2 answered reliably. Llama 4 Maverick returned 404 in the
  configured region.
- The kit's default judge is Claude Opus 5.5, which the trial does not serve; local runs use
  `gemma-4-26b-judge`, so judged scores are approximate.
- The local Gemma judge can fail on a task: on landscape-sheet-revision (custom-openai run) it
  returned an empty criteria list (`criterion index mismatch: missing [0..17]`) on all 3 attempts
  and again on `--regrade`. Such tasks show as "grader failed" and count 0; report them as
  unmeasured.
- Start the model proxy with `local.env` loaded (`set -a; . ./local.env; set +a`). Without
  `VERTEXAI_PROJECT` the kit check's model stage fails with `Could not resolve project_id`.
- After a reboot, piping a script into `wsl ... bash -s` from Git Bash returned no output at all.
  Writing the script to a file and running `wsl -d Ubuntu-24.04 -- bash -l <file>` works.
- Windows Smart App Control can block `pytest.exe` ("An Application Control policy has blocked
  this file"). `python -m pytest` runs the same tests.
