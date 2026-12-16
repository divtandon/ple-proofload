"""Summarize an agent trajectory.json in a few lines, so failures can be sorted without reading it all.

Usage: python scripts/trajectory.py TRAJECTORY.json [...]
"""
import collections
import json
import re
import sys

EXIT = re.compile(r"exit_code=(-?\d+)")
EXT = re.compile(r"\.(pdf|xlsx?|csv|docx?|dxf|ifc|fcstd|png|jpe?g|json|txt|md)\b", re.I)


def summarize(traj):
    tools = collections.Counter()
    failed, exts = [], collections.Counter()
    for step in traj.get("steps", []):
        for call in step.get("tool_calls") or []:
            name = call.get("function_name") or call.get("name") or "?"
            tools[name] += 1
            args = json.dumps(call.get("arguments", ""))
            exts.update(e.lower() for e in EXT.findall(args))
        obs = json.dumps(step.get("observation", ""))
        codes = [int(c) for c in EXIT.findall(obs)]
        if any(codes):
            cmd = (step.get("tool_calls") or [{}])[0].get("arguments", {})
            failed.append(str(cmd.get("command", cmd) if isinstance(cmd, dict) else cmd)[:80])
    agent_steps = [s for s in traj.get("steps", []) if s.get("source") == "agent"]
    last = agent_steps[-1].get("message", "") if agent_steps else ""
    m = traj.get("final_metrics", {})
    return {
        "steps": len(agent_steps),
        "tools": dict(tools.most_common()),
        "failed_commands": len(failed),
        "first_failures": failed[:3],
        "file_types": dict(exts.most_common()),
        "final_message_chars": len(last),
        "prompt_tokens": m.get("total_prompt_tokens"),
        "completion_tokens": m.get("total_completion_tokens"),
    }


def main(paths):
    for p in paths:
        with open(p) as f:
            s = summarize(json.load(f))
        print(p)
        for k, v in s.items():
            print(f"  {k}: {v}")
    return 0 if paths else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
