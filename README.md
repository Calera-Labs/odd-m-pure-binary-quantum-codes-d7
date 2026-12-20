# Three New Odd-$m$ Pure Binary Qubit Quantum Codes (`[[55, 28, 7]]_2`, `[[56, 29, 7]]_2`, `[[62, 33, 7]]_2`) and One Independent Additive Realization of `[[50, 24, 7]]_2`

**Author / Affiliation:** Casey Lee Race, Calera Computing, Inc. (`support@caleralabs.com`) · ORCID: `0009-0006-5237-1112`  
**Date:** 2026-12-20 (UTC)  
**Zenodo DOI:** [`10.5281/zenodo.25458436`](https://doi.org/10.5281/zenodo.25458436)  
**External Benchmark:** Markus Grassl's `codetables.de` binary qubit (`q=4`) tables ([`https://codetables.de/QECC/`](https://codetables.de/QECC/), queried live 2026-12-20 UTC)

---

## Summary of Verified Codes

Using **Cyclic Divisor Graph-State Subcodes + Commuting $\mathbb{F}_2$ Symplectic Hitting-Set Boosting**, we constructed and exhaustively verified **four PURE, strictly non-$\mathbb{F}_4$-linear binary qubit stabilizer codes $[[n, k, 7]]_2$** improving four live cells on `codetables.de` from $d = 6$ to $d = 7$:

| ID | Pure Code | $m = n - k$ | Live `codetables.de` (`q=4`) | Literature Status | Exhaustive wt $\le 3$ Paulis Checked | Receipt SHA-256 (prefix) |
| :--- | :---: | :---: | :---: | :--- | ---: | :--- |
| **`CALERA-QEC-D7-02`** | **`[[55, 28, 7]]_2` (PURE)** | `27` (**odd**) | `6..9` | **New odd-$m$ record (`+1`, `6 → 7`)** | `721,876` | `f094534279a03843` |
| **`CALERA-QEC-D7-03`** | **`[[56, 29, 7]]_2` (PURE)** | `27` (**odd**) | `6..9` | **New odd-$m$ record (`+1`, `6 → 7`)** | `762,469` | `6701bf5240908384` |
| **`CALERA-QEC-D7-04`** | **`[[62, 33, 7]]_2` (PURE)** | `29` (**odd**) | `6..10` | **New odd-$m$ record (`+1`, `6 → 7`)** | `1,038,346` | `d96e54993c61f0ab` |
| **`CALERA-QEC-D7-01`** | **`[[50, 24, 7]]_2` (PURE)** | `26` (even) | `6..9` | **Beats live `codetables.de` (`6 → 7`); independent non-$\mathbb{F}_4$-linear additive realization matching Yu & Zhu (*IJTP* 2024)** | `540,376` | `42f53b6725a7580a` |

**Prior-Art Note on `[[50, 24, 7]]_2`:** Cong Yu and Shixin Zhu (*"New Binary Quantum Codes from Group Rings and Skew Group Rings"*, *International Journal of Theoretical Physics* **63**, Article 27, Jan 2024, DOI `10.1007/s10773-023-05545-z`) previously constructed a `[[50, 24, 7]]_2` binary quantum code via group rings / skew group rings over $\mathbb{F}_4$, which had not yet been entered into `codetables.de` as of 2026-12-20. Our `[[50, 24, 7]]_2` is an independent, strictly non-$\mathbb{F}_4$-linear additive realization. The three odd-$m$ codes (`[[55, 28, 7]]_2`, `[[56, 29, 7]]_2`, `[[62, 33, 7]]_2`) cannot be realized by any $\mathbb{F}_4$-linear construction (since $\mathbb{F}_4$-linearity forces $m = n - k$ even) and, to the best of our knowledge relative to live `codetables.de` (verified 2026-12-20) and published literature, establish three new odd-$m$ records for standard ($c = 0$) binary stabilizer codes.

---

## Independent Self-Contained Verification

Every code and certificate in this package is 100% self-contained and verifiable for Tiers 1–2 using standard open-source tools (Magma is only needed for the optional codetables.de script):

1. **Exhaustive Python + C (`gcc -O3`) Verifier:**
   ```bash
   python3 verifier/verify_qec_d7_standalone.py
   ```
   Verifies pairwise symplectic commutativity, exact $\mathbb{F}_2$-rank $m$, exhaustive absence of any non-identity stabilizer or logical operator of weight $\le 6$ (`PURE`, $d \ge 7$), explicit weight-7 logical witness ($d = 7$ exact), and SHA-256 receipts.
2. **Machine-Checked Lean 4 Kernel Proof (`Lean 4.33.0`, zero `sorry`, zero `native_decide`, standard axioms `[propext, Quot.sound]` only):**
   ```bash
   lean certificates/PureBinaryQECD7Records.lean
   ```
   Certifies exact dimensions, pairwise symplectic commutativity, full $\mathbb{F}_2$-rank via explicit pivot-inverse witnesses, and exact weight-7 logical witnesses for all 4 codes.
3. **Independent NumPy cross-check:** `python3 verifier/verify_qec_d7_numpy_crosscheck.py` re-implements commutation, rank, dim(S∩ωS), and the weight-≤3 collision test.
4. **MAGMA Submission Script (format cross-check; requires proprietary Magma, not an independent proof) (`submission/grassl_codetables_submission.txt`):**
   Uses `AdditiveCode(GF(2), M_n_k)` directly (because all 4 codes are strictly non-$\mathbb{F}_4$-linear) followed by `QuantumCode(C_n_k)`.

---

## Verification Scope

Tier 1 (exhaustive weight-$\le 3$ syndrome-collision check over all $3{,}063{,}067$ operators) is the only tier establishing purity and $d \ge 7$. Lean 4.33.0 certifies dimensions, pairwise commutativity, exact $\mathbb{F}_2$-rank, and an explicit weight-7 logical witness ($d \le 7$, with `#print axioms` included in `PureBinaryQECD7Records.lean`). The discovery search prototype is not bundled; all four codes are explicit and fully verifiable without it, and Section 2.5 of `preprint/main.pdf` specifies the complete 4-stage algorithmic procedure and exact base-family parameters.

## License

© 2026 Calera Computing, Inc.  
- Preprint text, figures, tables, and JSON code certificates: **CC-BY-4.0**  
- Verification scripts and formal proofs (`verifier/*.py`, `certificates/*.lean`, `submission/grassl_codetables_submission.txt`): **MIT License**
