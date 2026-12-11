# Research-Based Data Validation & Plausibility Comparison

This document compares methodological standards and empirical patterns from the **15 selected peer-reviewed studies (12 recent 2022–2026 + 3 foundational)** against the current outputs of the **Azamgarh LULC Monitoring & Prediction System**.

> **Critical Provenance Disclosure:**  
> Live Google Earth Engine processing (`python src/pipeline.py --mode live`) has **not yet been executed** because `.env` / Earth Engine credentials are not configured offline. Current project numbers come from the **offline synthetic demonstration rasters** (`data/outputs/provenance.json: is_synthetic = true`) and **must not be presented as validated satellite measurements**.

---

## 1. Comparison of Project Outputs vs. 2022–2026 Literature Benchmarks

| Dimension | Recent Literature Benchmark (2022–2026) | Current Project Output (Synthetic Offline Baseline) | Plausibility & Alignment |
|---|---|---|---|
| **Urbanization & Built-up Expansion** | **Ajmal & Jamal (2023); Ajmal et al. (2026); Khan & Khan (2025); Kumar & Agrawal (2023):** Built-up expansion replaces peripheral cropland and urban green spaces in UP. | **Built-up Areas:** 12.60% (2019) $\to$ 16.74% (2025) (+167.84 km²). | **Directionally consistent** with UP urbanization trends; live GEE run required for actual district hectarage. |
| **Agricultural Contraction & 2030/2035 CA-Markov** | **Singh et al. (2024); Roy et al. (2024/2026); Kumar & Agrawal (2023):** Cropland contracts steadily under CA-Markov / MLP-Markov projections to 2030–2050. | **Agriculture:** 72.03% (2019) $\to$ 67.89% (2025) $\to$ 63.58% (2030 Baseline). | **Model-based exploratory projection** aligned with CA-Markov behavior; subject to Markov stationarity. |
| **Sentinel-2 + RF + Spectral Indices on GEE** | **Suman et al. (2026); Shruthi et al. (2026); Srivastava et al. (2026); Roy et al. (2024/2026):** Sentinel-2 10–20 m + RF + NDVI/NDWI/MNDWI/NDBI outperforms 30 m Landsat and other ML models. | Random Forest (`n_estimators=100`, `max_depth=16`) using NDVI, NDWI, MNDWI, NDBI, NIR/SWIR, Green/Red, $\Delta$NDVI. | **Fully aligned** with 2024–2026 Indian LULC research standards. |
| **Cloud Screening & Reference Guidance** | **Pasquarella et al. (2023); Brown et al. (2022):** Cloud Score+ (`cs_cdf >= 0.60`) + Dynamic World V1 guidance. | Configured in `config/settings.yaml` and `src/data/data_audit.py`. | **Architecture verified**; awaiting live GEE execution. |
| **Spatial Cross-Validation & Accuracy** | **Shandu et al. (2025/2026); Olofsson et al. (2014); Breiman (2001):** Spatial block CV + area-adjusted error matrix with 95% CIs. | 5 km × 5 km spatial blocks; 92.75% OA, $\kappa = 0.909$, 97.27% Olofsson OA (synthetic fixture). | **Pipeline verified**; empirical Azamgarh accuracy pending photo-interpreted ground truth. |
| **Backtesting & Figure of Merit** | **Pontius et al. (2008):** Three-map hindcasting & FoM. | 2019 $\to$ 2022 predicting 2025: 95.72% agreement, $\kappa = 0.9148$, FoM = 0.0161. | **Validates hindcasting code**; highlights persistence vs. true change skill. |

---

## 2. Explaining Expected Differences Between Studies

1. **Study Boundary Extent (City vs. District):** Ajmal & Jamal (2023), Ajmal et al. (2026), and Khan & Khan (2025) analyze **municipal cities** (Azamgarh City, Lucknow City), whereas our project covers **Azamgarh District (4,054 km²)**, where rural cropland dominates.
2. **Sensor Spatial Resolution:** Our pipeline uses **10–20 m Sentinel-2 MSI** (supported by Srivastava et al., 2026; Suman et al., 2026), whereas multi-decadal studies like Singh et al. (2024) and Kumar & Agrawal (2023) used **30 m Landsat**.
3. **Classification Schema:** Strictly enforces **5 harmonized classes**, whereas other studies may disaggregate fallow or orchard subclasses.
4. **Observation Windows:** Targets cloud-free **Rabi (Feb–Mar)** and **Post-Monsoon Kharif (Oct–Nov)** composites using Cloud Score+ (Pasquarella et al., 2023).
