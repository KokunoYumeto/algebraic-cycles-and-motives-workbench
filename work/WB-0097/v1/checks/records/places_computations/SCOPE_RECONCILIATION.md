# Scope reconciliation for the original finite certificates

Current reviewer: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed. Date: 2026-11-30.

All four attached programs were opened and rerun successfully. The three original number-field/classical-group runs are bound in RERUN_MANIFEST.json; the separate general-field run is bound in GENERAL_RERUN.json. The unchanged programs remain in the original attachment; the authored rerun harness identifies their exact paths and hashes.

The phrase “scalar subgroup finite enumeration” in GENERAL_RERUN.json is too broad. That loop constructs diagonal scalar examples and checks their finite identities for n=2,...,16; it does not enumerate arbitrary matrices or independently prove scalar rigidity. The all-cyclic-subgroup scalar argument is checked in the paper as a proof. Likewise, the finite factorial checks at n=2,...,14 do not prove the infinite obstruction. This clarification supersedes those descriptive words without altering the saved execution or stdout.

The permutation labels in the original number-field certificate put complex conjugation on labels 0,1 and the real pair on 2,3. The paper puts the real pair on 0,1 and the nonreal pair on 2,3. These conventions are conjugate. The new self-contained check_places_arithmetic.py uses the paper convention and verifies both commutator groups and the prescribed real-root exchange directly. Its 30 named finite assertions are in EXACT_ARITHMETIC.json.

The original classical-group programs verify displayed matrix identities, finite-dimensional ranks, adjoint degrees and elementary coefficient sums. They do not establish any arithmetic image, strong approximation, infinite compactness or cohomology-transport theorem. Those arguments are separately checked in the manuscript and independent reports. No computation or independent attempt is multiplied merely because several original IDs or printed statements use the same calculation.
