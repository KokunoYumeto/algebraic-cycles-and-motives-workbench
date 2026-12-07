#!/usr/bin/env python3
"""Reproduce the two controls in fresh directories using only the stdlib."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import time


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    here = Path(__file__).resolve().parent
    results = here / "clean_rerun_results"
    results.mkdir(exist_ok=True)
    tasks = [
        ("check_variable_controls.py", "variable_controls_results.json"),
        ("check_arithmetic_regulator_controls.py",
         "arithmetic_regulator_controls_results.json"),
    ]
    receipt = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "python_version": sys.version,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "external_dependencies": [],
        "method": "Each fresh directory is checked empty; only its program is "
                  "copied in before execution with Python isolated mode (-I). "
                  "Expected output is never copied into the execution directory.",
        "runs": [],
    }
    for program, output in tasks:
        work = Path(tempfile.mkdtemp(prefix="p01_variable_clean_"))
        empty = not any(work.iterdir())
        assert empty
        copied = work / program
        shutil.copyfile(here / program, copied)
        argv = [sys.executable, "-I", program]
        start = time.monotonic()
        proc = subprocess.run(argv, cwd=work, text=True, capture_output=True)
        actual = work / output
        expected = here / "expected" / output
        match = actual.exists() and actual.read_bytes() == expected.read_bytes()
        entry = {
            "program": program,
            "program_sha256": sha(copied),
            "empty_before_program_copy": empty,
            "files_before_execution": [program],
            "working_directory": str(work),
            "command_argv": argv,
            "returncode": proc.returncode,
            "elapsed_seconds": time.monotonic() - start,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "expected_output_sha256": sha(expected),
            "actual_output_sha256": sha(actual) if actual.exists() else None,
            "byte_identical_to_expected": match,
        }
        receipt["runs"].append(entry)
        if actual.exists():
            shutil.copyfile(actual, results / output)
        # These are our reproducible products, not external sources.
        shutil.rmtree(work)
        entry["temporary_working_directory_removed_after_capture"] = True
    receipt["finished_utc"] = datetime.now(timezone.utc).isoformat()
    receipt["all_passed"] = all(
        x["returncode"] == 0 and x["byte_identical_to_expected"]
        for x in receipt["runs"]
    )
    (here / "clean_rerun_receipt.json").write_text(
        json.dumps(receipt, indent=2) + "\n"
    )
    print(json.dumps({
        "all_passed": receipt["all_passed"],
        "programs": len(tasks),
        "receipt": str(here / "clean_rerun_receipt.json"),
    }, indent=2))
    if not receipt["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
