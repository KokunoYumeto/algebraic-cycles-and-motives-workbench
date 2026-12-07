# Paper09 operational helper replay

## Result

PASS. The driver and all three operational helpers ran from a fresh delivered-input snapshot between 2026-12-07T04:19:07.164672+00:00 and 2026-12-07T04:19:26.031226+00:00. This is a portability/provenance check, not another mathematical reproof or source-reading claim.

- Findings compiler: all pre-existing fields of all44 accepted rows agree exactly;37 external findings remain, EXT36 stays demoted, and every absent source hash is explicitly historical rather than freshly rehashed.
- Literature compiler: exact28-key/locator coverage; a97-entry seed derived only from delivered global inputs becomes136 entries;87 historical audit events are reproduced; the seed byte prefixes and all5 final status annotations survive.
- Source acquisition:32 requests,30 actual fresh downloads,2 honestly logged failures, zero retries and zero cached external inputs. All applicable historical hash comparisons agree. No successful download is counted as a new mathematical reading.
- Driver: read-only input hashes remain unchanged and all4 program hashes equal the delivered versions. The actual article and real global files were not edited by these replays.

Failures: [{"filename": "Achinger_Zdanowicz_published_2017.pdf", "error": "HTTP Error 403: Forbidden"}, {"filename": "SGA6_retypeset.pdf", "error": "HTTP Error 503: Service Unavailable"}]

## Portable command

Use Python3; only the acquisition helper requires PyMuPDF (`fitz`). From any directory:

```bash
python /path/to/code/nonliftable_surfaces/replay_operational09.py \
  --base /path/to/deliverables \
  --work /tmp/paper09-new-operational-run \
  --sources /tmp/paper09-new-external-sources \
  --timeout 20 --workers 8
```

Both output roots must not already exist. They must be outside the read-only input root and separate from each other. The driver copies each helper and its required delivered inputs into a distinct new case. The completed audit used a newly copied input snapshot; its exact launch is in `DRIVER_INVOCATION.json`.

Each helper also accepts explicit `--base` and `--sources` arguments. The compiler source directory may be empty. It reads `OPERATIONAL_SOURCE_ACQUISITION_INPUTS.json`, derived exclusively from the delivered acquisition/provenance JSON, and labels absent-byte evidence `HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT` with `rehashed_in_this_run=false`. It never follows an old absolute source path to silently access cached bytes. Existing bytes under the explicitly supplied source root are hashed and labeled separately.

The original reading dates and scientific statements remain historical audit data. Operational timestamps are separate metadata. The final explicit VERIFIED/UNVERIFIED annotations are read from the delivered status-normalization record and are not lost on regeneration. The driver reconstructs the97-entry seed from delivered current globals, retaining their current status notes; it does not overwrite the actual global files.

## Evidence

`DELIVERED_INPUT_INVENTORY.json` and the three `*_INPUTS.json` files record exact input hashes. `COMMANDS.json` and `DRIVER_INVOCATION.json` record commands and times. The three stdout/stderr pairs preserve actual helper output; `driver_stdout.txt` preserves the returned driver result. `*_OUTPUTS.json` records complete case-file hashes. `VALIDATION.json` and `REPLAY_RESULT.json` give the comparisons. `generated_outputs/` contains only newly generated own audit records; third-party PDF/text copies stay outside this directory under the external source root.

The mathematical comparison is exact on every accepted findings field and on the complete28-key coverage JSON. New operational provenance fields and isolated absolute paths are not falsely presented as new scientific evidence. The two acquisition failures are expected-access outcomes, not hidden or retried.

Event sidecar: `../CHECK_EVENTS_operational_programs.tsv` has4 data rows, one for each actually executed program. No new program has been added after this successful run.
