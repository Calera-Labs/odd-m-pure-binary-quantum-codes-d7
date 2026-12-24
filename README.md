# Pure Binary Quantum Code Records (`d = 7`, `n = 34..62`) — Version 2.0

Explicit pure, strictly non-$\mathbb{F}_4$-linear binary qubit stabilizer codes $[[n, k, 7]]_2$ raising **11 distinct live entries (`6 → 7`)** on Markus Grassl's [codetables.de](https://codetables.de/QECC/) (`q = 4`, verified live `2026-12-20` and `2026-12-23`; zero overlap with all `192` codes / `1,873` raised entries of Girard `arXiv:2611.08744` except the superseded v1.0 cell `[[62,33]]`).

- **Author:** Casey Lee Race, Calera Computing, Inc. (`support@caleralabs.com`, ORCID: `0009-0006-5237-1112`)
- **Zenodo Concept DOI:** [`10.5281/zenodo.25458435`](https://doi.org/10.5281/zenodo.25458435) (v1.0: [`10.5281/zenodo.25458436`](https://doi.org/10.5281/zenodo.25458436); v2.0: [`10.5281/zenodo.25585621`](https://doi.org/10.5281/zenodo.25585621))
- **Licensing:** Paper `CC-BY-4.0`; code and verification certificates `MIT`.

## Verified Codes (10 Explicit Codes / 11 Raised Live `codetables.de` Cells)

### Seven Undominated Frontier Codes
| Record ID | Code | $m = n-k$ | Live `codetables.de` | $\dim_{\mathbb{F}_2}(\mathcal{S}\cap\omega\mathcal{S})$ | `wt-6` Killed | Notes |
|---|---|---:|---|---:|---:|---|
| `CALERA-QEC-D7-05` | **`[[34,11,7]]_2`** | `23` (odd) | `6..9 → 7..9` (`2005-06-29`) | `0` | `143` | Bordered `1+3×11`, 1-row HS |
| `CALERA-QEC-D7-06` | **`[[41,16,7]]_2`** | `25` (odd) | `6..9 → 7..9` (`2006-04-03`) | `0` | `140` | Bordered `1+2×20` + proj., 1-row HS |
| `CALERA-QEC-D7-07` | **`[[50,25,7]]_2`** | `25` (odd) | `6..9 → 7..9` (`2006-04-03`) | `0` | `275` | `2×25`, `div={x+1}`, dominates `[[50,24,7]]_2` (`+1 k`) |
| `CALERA-QEC-D7-08` | **`[[54,28,7]]_2`** | `26` (even) | `6..9 → 7..9` (`2006-04-03`) | `0` | `378` | `2×27`, `div={x^2+x+1}`, lengthens to `[[55,28,>=7]]_2` |
| `CALERA-QEC-D7-03` | **`[[56,29,7]]_2`** | `27` (odd) | `6..9 → 7..9` | `0` | `98` | Even-period `2×28`, 1-row HS |
| `CALERA-QEC-D7-09` | **`[[57,30,7]]_2`** | `27` (odd) | `6..9 → 7..9` (`2006-04-03`) | `2` | `224` | Bordered `1+2×28`, `div={x^3+x^2+1}`, `a=1`, 1-row HS |
| `CALERA-QEC-D7-10` | **`[[62,35,7]]_2`** | `27` (odd) | `6..9 → 7..9` (`2006-04-03`) | `0` | `279` | `2×31`, `div={g_55}`, raises `[[62,34]]` (`6..10→7..10`) & dominates `[[62,33,7]]_2` (`+2 k`) |

### Three Retained Version 1.0 Provenance Codes
- `CALERA-QEC-D7-01`: `[[50,24,7]]_2` (`m=26`, `dim=2`, independent non-$\mathbb{F}_4$-linear realization matching Yu & Zhu *IJTP* 2024, DOI `10.1007/s10773-023-05545-z`; superseded by `[[50,25,7]]_2`).
- `CALERA-QEC-D7-02`: `[[55,28,7]]_2` (`m=27` odd, `dim=0`; superseded by `[[54,28,7]]_2` + 1 qubit).
- `CALERA-QEC-D7-04`: `[[62,33,7]]_2` (`m=29` odd, `dim=0`; superseded by `[[62,35,7]]_2` subcode).

## Independent Verification
- **Tier 1 (Python/C + NumPy):** `6,591,139` weight-$\le 3$ Paulis exhaustively verified collision-free (`PURE`, exact `d = 7` with explicit weight-7 logical witnesses):
  ```bash
  python3 verifier/verify_qec_d7_standalone.py
  python3 verifier/verify_qec_d7_numpy_crosscheck.py
  ```
- **Tier 2 (Lean 4.33.0):** `40` zero-`sorry`, zero-`native_decide` kernel theorems (`[propext, Quot.sound]` only):
  ```bash
  lean certificates/PureBinaryQECD7Records.lean
  ```
- **Tier 3 (Magma):** `submission/grassl_codetables_submission.txt` using `AdditiveCode(GF(2), M)`.
