#!/usr/bin/env python3
"""Replay all three included programs from paths relative to this file."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys


def main():
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir',type=Path,default=base/'replay')
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True,exist_ok=True)
    env = os.environ.copy()
    env.pop('PYTHONOPTIMIZE',None)
    jobs = [
        ('current/check_elliptic_and_periods.py','elliptic_period_results.json',True),
        ('historical/period_matrix_check.py','historical_period_matrix.json',False),
        ('historical/check_arithmetic.py','historical_arithmetic.txt',False),
    ]
    records = []
    for relative,name,writes_file in jobs:
        program = base/'programs'/relative
        destination = output/name
        command = [sys.executable,'-B',str(program)]
        if writes_file:
            command += ['--output',str(destination)]
        run = subprocess.run(command,cwd=base,env=env,capture_output=True,check=True)
        (output/(name+'.stderr.txt')).write_bytes(run.stderr)
        if writes_file:
            (output/(name+'.stdout.txt')).write_bytes(run.stdout)
        else:
            destination.write_bytes(run.stdout)
        expected = (base/'expected'/name).read_bytes()
        actual = destination.read_bytes()
        if actual != expected:
            raise SystemExit('Output differs from checked exact output: '+name)
        records.append({'program':relative,'exit_code':run.returncode,
                        'program_sha256':hashlib.sha256(program.read_bytes()).hexdigest(),
                        'output':name,'output_sha256':hashlib.sha256(actual).hexdigest(),
                        'byte_identical_to_expected':True})
    report = {'status':'PASS','assertions_enabled_in_child_processes':True,'programs':records}
    (output/'run_report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
