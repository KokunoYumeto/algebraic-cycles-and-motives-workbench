# A further source issue: simplicity after finite-field extension

3 December 2026. Found during the root's primary-source comparison. The incidence reviewer completed a separate targeted check before insertion and confirmed the statement, proof, and original Proposition 1.2 locator. This was an exposed targeted check, not a blind reconstruction.

In Thakur, arXiv:2001.00210v1, subsection 1.1, the unnumbered consequence immediately after the proposition on simplicity after extension asserts absolute simplicity exactly when Q(π^N)=Q(π) for every positive integer N. The source copy has this sentence at lines 307–309; its complete file digest is recorded in the main source table. This note addresses that explicit all-positive-powers assertion, so it does not rely on an interpretation of the preceding paragraph's letter N.

The exact relation supplied by base extension is as follows. Put E=Q(π), E_N=Q(π^N), d=ind(D_π), and d_N=ind(D_(π^N)). The base-extension functor sends the Frobenius endomorphism π to π^N. Every conjugate of π^N occurs [E:E_N] times among the conjugates of π. Hence the characteristic polynomial after extension is the minimal polynomial of π^N raised to [E:E_N]d. Honda–Tate gives the simple variety of π^N characteristic-polynomial exponent d_N. Tate's theorem therefore gives the actual isogeny

    (A_π)_(F_(q^N)) ∼ A_(π^N) ^ e_N,
    e_N = [E:E_N]d/d_N.

The integer e_N is positive. Simplicity is equivalent to e_N=1, or [E_N:Q]d_N=[E:Q]d. This is the degree-and-index expression that remains invariant when a simple variety stays simple.

Use the already proved lowering example in this review: β³=α=3+3√(−2), β a Weil 3-number, E=Q(β) of degree 6, d=1, and E₃=Q(α)=Q(√(−2)) of degree 2 with d₃=3. Thus e₃=3·1/3=1. The proof of the lowering example identifies its geometric class with the geometrically simple threefold of α; consequently A_β is geometrically simple while E₃ is a proper subfield of E. This refutes the source's all-powers field-equality criterion.

The current manuscript's arguments keep both the field and the division index and are unaffected. The exact base-extension map and multiplicity computation above explain the relation to the incorrect criterion; no categorical separation is asserted.

## Actual-source postcheck

Root opened the inserted Remark 6.1 (`rem:base-change`) after insertion and checked the displayed isogeny, multiplicity, all-positive-N quantifier and the six-to-two degree example against this proof. The inserted statement passes. The exact degree and index formula retains the cited DKRV §3.4 credit.
