"""Replay the unchanged independent checker with output confined to this directory.

Inputs: the sibling REFEREE09_INDEPENDENT_EXACT_CHECKS.py and, if requested,
the delivered frozen reference JSON. Dependencies: Python 3 and SymPy.
Only elapsed_seconds is excluded when comparing mathematical output.
"""
from pathlib import Path
import argparse
import importlib.util
import json

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, default=Path("REPLAY_RESULT.json"))
parser.add_argument("--expected", type=Path)
args = parser.parse_args()
checker_path = Path(__file__).resolve().with_name("REFEREE09_INDEPENDENT_EXACT_CHECKS.py")
spec = importlib.util.spec_from_file_location("referee09_unchanged_checker", checker_path)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
checker.OUT = args.output
checker.main()
if args.expected is not None:
    actual = json.loads(args.output.read_text())
    expected = json.loads(args.expected.read_text())
    actual.pop("elapsed_seconds", None)
    expected.pop("elapsed_seconds", None)
    if actual != expected:
        raise SystemExit("FAIL: mathematical result differs from the frozen reference")
    print(json.dumps({"comparison": "PASS", "excluded_field": "elapsed_seconds",
                      "expected": str(args.expected), "actual": str(args.output)}))
