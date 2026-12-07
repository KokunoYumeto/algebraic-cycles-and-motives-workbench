#!/usr/bin/env python3
"""Run the delivered checker once in a newly created isolated directory."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--work-root", type=Path, required=True)
    args = parser.parse_args()
    package = Path(__file__).resolve().parent
    args.work_root.mkdir(parents=True, exist_ok=True)
    isolated = Path(
        tempfile.mkdtemp(prefix="independent01_reconstructed_", dir=args.work_root)
    )
    names = ("checks.py", "requirements.txt")
    for name in names:
        shutil.copyfile(package / name, isolated / name)
    before = sorted(path.name for path in isolated.iterdir())
    if before != sorted(names):
        raise RuntimeError(f"Unexpected initial contents: {before}")
    inputs = {name: sha256(isolated / name) for name in names}
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    command = [sys.executable, "-I", "-B", "checks.py"]
    result = subprocess.run(
        command, cwd=isolated, capture_output=True, text=True, timeout=180
    )
    finished = dt.datetime.now(dt.timezone.utc).isoformat()
    (package / "replay_stdout.txt").write_text(result.stdout, encoding="utf-8")
    (package / "replay_stderr.txt").write_text(result.stderr, encoding="utf-8")
    after = sorted(path.name for path in isolated.iterdir())
    output = isolated / "check_results.json"
    output_hash = sha256(output) if output.is_file() else None
    if output.is_file():
        shutil.copyfile(output, package / output.name)
    delivered_equal = all(
        sha256(package / name) == inputs[name] == sha256(isolated / name)
        for name in names
    )
    record = {
        "status": (
            "passed"
            if result.returncode == 0 and delivered_equal and output.is_file()
            else "failed"
        ),
        "provenance": "Fresh isolated replay of newly reconstructed source.",
        "utc_started": started,
        "utc_finished": finished,
        "command_argv": command,
        "cwd": str(isolated),
        "initial_files": before,
        "final_files": after,
        "input_sha256": inputs,
        "delivered_and_replayed_inputs_identical": delivered_equal,
        "exit_code": result.returncode,
        "stderr_empty": not result.stderr,
        "output_sha256": output_hash,
        "replay_driver_sha256": sha256(Path(__file__)),
        "no_external_mathematical_inputs": True,
    }
    (package / "REPLAY.json").write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(result.stdout, end="")
    print(f"isolated_directory: {isolated}")
    print(f"replay_status: {record['status']}")
    if record["status"] != "passed":
        print(result.stderr, file=sys.stderr, end="")
        raise SystemExit(result.returncode or 1)


if __name__ == "__main__":
    main()
