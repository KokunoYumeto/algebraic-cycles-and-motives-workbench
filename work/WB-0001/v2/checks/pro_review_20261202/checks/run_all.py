#!/usr/bin/env python3
"""Offline replay of the exact E_H01_DELIGNE_v3 checks into a fresh directory.
GPT-6 Astra Pro (OpenAI), 2 December 2026. CC0.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE=Path(__file__).resolve().parent


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def comparable(value):
    if isinstance(value,dict):
        return {k:comparable(v) for k,v in value.items() if k not in ['elapsed_seconds','sympy_version']}
    if isinstance(value,list):return [comparable(x) for x in value]
    return value


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    destination=(args.output or HERE/('replay_'+stamp)).resolve()
    if destination.exists():raise SystemExit('Refusing to overwrite '+str(destination))
    import sympy
    manifest=HERE/'MANIFEST.sha256';verified=0
    if manifest.exists():
        for line in manifest.read_text().splitlines():
            expected,name=line.split('  ',1)
            assert sha(HERE/name)==expected,'Manifest mismatch: '+name
            verified+=1
    destination.mkdir(parents=True)
    records=[]
    for script,output in [('check_determinants_and_matrices.py','determinants_and_matrices_results.json'),
                          ('check_gauss_remainder.py','gauss_remainder_results.json')]:
        shutil.copy2(HERE/script,destination/script)
        command=[sys.executable,str(destination/script)]
        started=time.monotonic()
        result=subprocess.run(command,cwd=destination,capture_output=True,text=True)
        (destination/(Path(script).stem+'.stdout.txt')).write_text(result.stdout)
        (destination/(Path(script).stem+'.stderr.txt')).write_text(result.stderr)
        assert result.returncode==0,result.stderr
        archived=json.loads((HERE/output).read_text());fresh=json.loads((destination/output).read_text())
        assert comparable(archived)==comparable(fresh),'Exact mathematical data differ: '+script
        records.append(dict(command=command,exit_code=result.returncode,wall_seconds=time.monotonic()-started,
                            source_sha256=sha(destination/script),archived_results_sha256=sha(HERE/output),
                            fresh_results_sha256=sha(destination/output),exact_mathematical_data_match=True))
        print(script+': PASS',flush=True)
    receipt=dict(recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),python=sys.version,
                 sympy_version=sympy.__version__,manifest_entries_verified=verified,records=records,outcome='PASS',
                 scope='Fresh offline execution of both packaged scripts; exact data compared, excluding runtime version and elapsed time only')
    (destination/'REPLAY_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('All exact mathematical data match; outputs: '+str(destination))


if __name__=='__main__':main()
