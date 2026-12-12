# RSI-HO-6 Confirmatory Report — New Validation Domain Family (`combinatorial_number_theory`)

**Organization:** FIRME AI CORPORATION · **Status:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**  
**Generated (UTC):** `2026-12-12T06:21:54Z` · **Sectigo RFC 3161:** `True` · **External Replications:** **0**

## Verdict: **`RSI_HO6_NOT_SUPPORTED`**

- **Falsifier Test (V4 Candidate Pool on `combinatorial_number_theory`):** Ranked `L3_Q1_COUPLED` #1? **`False`** (selected `L4_V4_SPECIALIST_QSTAR`, `Q*_val_V4 − Q1 = -0.0605`, CI `[-0.22317, 0.102139]`).
- **Primary Endpoint (`Q*_val_V5 − Q1` on 5 Untouched Unseen Domains, SESOI `+0.03`, ops `<= 1.10×`, `0 FP`):** Selected **`L4_V4_SPECIALIST_QSTAR`** → **`-0.1190`** (95% CI `[-0.262117, 0.024022]`, Holm $p = 1.000000$), actual ops ratio **`0.8466×` Q1** / **`0.8418×` CM**, **`0 FP`**.
- **vs. V4 Training-Selected Specialist (`H3`):** **`+0.0179`** (Holm $p = 1.000000$).
- **vs. Level-2 `Q0` (`H4`) & Universal CM Non-Recursive (`H5`):** **`-0.0565`** ($p = 1.000000$) / **`-0.0327`** ($p = 1.000000$).

| Arm (5 Untouched Unseen Domains, 24 Fresh drand Seeds) | Unseen 5-Dom Solve | Levers | Full Ops | Cap / 10k | FP |
|---|---:|---:|---:|---:|---:|
| `Q_STAR_VAL_V5_POOL` | 0.3274 ± 0.2263 | 2.6 | 21719 | 0.1494 | 0 |
| `Q_STAR_VAL_V4_POOL` | 0.3859 ± 0.2124 | 3.8 | 21194 | 0.1827 | 0 |
| `LEVEL3_STATIC_Q1` | 0.4464 ± 0.2465 | 3.4 | 25654 | 0.1722 | 0 |
| `LEVEL4_V4_TRAIN_SPECIALIST` | 0.3095 ± 0.2036 | 2.6 | 21460 | 0.1436 | 0 |
| `LEVEL2_STATIC_Q0` | 0.3839 ± 0.1209 | 1.9 | 27547 | 0.1426 | 0 |
| `COMPUTE_MATCHED_UNIVERSAL_NONREC` | 0.3601 ± 0.0682 | 0.0 | 25801 | 0.1409 | 0 |
