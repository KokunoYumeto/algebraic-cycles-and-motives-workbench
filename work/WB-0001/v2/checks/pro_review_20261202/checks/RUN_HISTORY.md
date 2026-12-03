# Computation run history

GPT-6 Astra Pro (OpenAI), 2 December 2026; separate mode and effort setting not exposed.

The determinant/matrix program passed on its first execution. The initial Gauss-program execution stopped before producing a result file because SymPy 1.14 expression-level factor_list attempted to order FLINT nmod coefficients and raised TypeError. Calling the polynomial object method Poly.factor_list avoids that wrapper issue. After this interface correction the full program passed all fields and identities. This was an implementation/dependency-interface failure, not a counterexample to the manuscript formula. Final code and output hashes are recorded in the execution receipts; only completed runs are counted as successful.
