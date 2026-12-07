# Exact Brauer example checks

Run `python check_examples.py` from this directory. Python 3 standard library only; no network or optional package. Standard output must exactly match `expected_output.json`. A rerun from an otherwise empty directory containing only those two files passed; see `clean_rerun.json`.

The script checks point counts, projective gradients, explicit elliptic group operations over F16, the order-five seed and Frobenius orbit, valuation samples, a rational Frobenius centralizer, the formal-group inverse coefficient distinguishing alpha2 from the ordinary control, the closed-pushout product formula, full-rank valuation matrices and failure of right exactness of unipotent invariants. Eight false controls are named in output. The geometric and unbounded statements require the written proofs; finite sampling is not a proof of those statements.
