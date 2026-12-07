# Elliptic Group Controls

Run `python3 -I check_elliptic_group_controls.py` from a directory containing only the delivered script. Python standard library only; no network or other input is used. Standard output must match `expected_output.json`. The fresh-directory receipt is `clean_rerun.json`.

The program enumerates finite abelian p-groups from their definitions, computes socles of successive p-power images, and checks the Ulm-index shift for p=2,3,5. The false control compares Z/p plus Z/p³ with two copies of Z/p²: equal group order and p-rank do not determine their cyclic multiplicities. Every false claim must be rejected.

These are finite algebraic controls. They do not prove the geometric theorem, countably infinite multiplicities, or absence of infinite-height elements; those have complete arguments in the paper and the separate reconstruction record.
