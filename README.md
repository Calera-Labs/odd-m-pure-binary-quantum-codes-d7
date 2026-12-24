# Five New Odd-$m$ Pure Binary Qubit Quantum Codes (`[[34, 11, 7]]_2`, `[[41, 16, 7]]_2`, `[[55, 28, 7]]_2`, `[[56, 29, 7]]_2`, `[[62, 33, 7]]_2`) and One Independent Additive Realization of `[[50, 24, 7]]_2` (v2.0)

**Author / Affiliation:** Casey Lee Race, Calera Computing, Inc. (`support@caleralabs.com`) · ORCID: `0009-0006-5237-1112`  
**Version:** `2.0` (`2026-12-23 UTC`; extends v1.0 [`10.5281/zenodo.25458436`](https://doi.org/10.5281/zenodo.25458436) under concept DOI [`10.5281/zenodo.25458435`](https://doi.org/10.5281/zenodo.25458435))  
**External Benchmark:** Markus Grassl's `codetables.de` binary qubit (`q=4`) tables ([`https://codetables.de/QECC/`](https://codetables.de/QECC/), queried live 2026-12-20 and 2026-12-23 UTC)

---

## Summary of Verified Codes (`6 / 6` Pure, Strictly Non-$\mathbb{F}_4$-Linear)

Using **Cyclic and Bordered-Cyclic Divisor Graph-State Subcodes + Commuting $\mathbb{F}_2$ Symplectic Hitting-Set Boosting**, we constructed and exhaustively verified **six PURE, strictly non-$\mathbb{F}_4$-linear binary qubit stabilizer codes $[[n, k, 7]]_2$** improving six live cells on `codetables.de` from $d = 6$ to $d = 7$:

| ID | Pure Code | $m = n - k$ | Live `codetables.de` (`q=4`) | $\dim(\mathcal{S}\cap\omega\mathcal{S})$ | Literature Status | Exhaustive wt $\le 3$ Paulis Checked | Receipt SHA-256 (prefix) |
| :--- | :---: | :---: | :---: | :---: | :--- | ---: | :--- |
| **`CALERA-QEC-D7-05`** *(v2.0)* | **`[[34, 11, 7]]_2` (PURE)** | `23` (**odd**) | `6..9` *(mod 2005-06-29)* | `0` | **New odd-$m$ record (`+1`, `6 → 7`)** | `166,720` | `83742760b5904999` |
| **`CALERA-QEC-D7-06`** *(v2.0)* | **`[[41, 16, 7]]_2` (PURE)** | `25` (**odd**) | `6..9` *(mod 2006-04-03)* | `0` | **New odd-$m$ record (`+1`, `6 → 7`)** | `295,324` | `08c6e5c9173ec2a2` |
| **`CALERA-QEC-D7-02`** *(v1.0)* | **`[[55, 28, 7]]_2` (PURE)** | `27` (**odd**) | `6..9` | `0` | **New odd-$m$ record (`+1`, `6 → 7`)** | `721,876` | `f094534279a03843` |
| **`CALERA-QEC-D7-03`** *(v1.0)* | **`[[56, 29, 7]]_2` (PURE)** | `27` (**odd**) | `6..9` | `0` | **New odd-$m$ record (`+1`, `6 → 7`)** | `762,469` | `6701bf5240908384` |
| **`CALERA-QEC-D7-04`** *(v1.0)* | **`[[62, 33, 7]]_2` (PURE)** | `29` (**odd**) | `6..10` | `0` | **New odd-$m$ record (`+1`, `6 → 7`)** | `1,038,346` | `d96e54993c61f0ab` |
| **`CALERA-QEC-D7-01`** *(v1.0)* | **`[[50, 24, 7]]_2` (PURE)** | `26` (even) | `6..9` | `2` | **Beats live `codetables.de` (`6 → 7`); indep. additive realization matching Yu & Zhu (*IJTP* 2024)** | `540,376` | `42f53b6725a7580a` |

**Total exhaustive weight-$\le 3$ Pauli operators checked across all 6 codes:** **`3,525,111`** (zero syndrome collisions — certifies purity and $d \ge 7$; explicit weight-7 logical witnesses certify $d = 7$ exact).

---

## Independent Self-Contained Verification

1. **Exhaustive Python + C (`gcc -O3`) Verifier:**
   ```bash
   python3 verifier/verify_qec_d7_standalone.py
   ```
2. **Machine-Checked Lean 4 Kernel Proof (`Lean 4.33.0`, 24 theorems, zero `sorry`, zero `native_decide`, standard axioms `[propext, Quot.sound]` only):**
   ```bash
   lean certificates/PureBinaryQECD7Records.lean
   ```
3. **Independent NumPy cross-check:**
   ```bash
   python3 verifier/verify_qec_d7_numpy_crosscheck.py
   ```
4. **MAGMA Submission Script (`submission/grassl_codetables_submission.txt`):** Uses `AdditiveCode(GF(2), M)` directly (all 6 codes are strictly non-$\mathbb{F}_4$-linear) followed by `QuantumCode(...)`.

## License

© 2026 Calera Computing, Inc.  
- Preprint text, figures, tables, and JSON code certificates: **CC-BY-4.0**  
- Verification scripts and formal proofs (`verifier/*.py`, `certificates/*.lean`, `submission/grassl_codetables_submission.txt`): **MIT License**
