# FINAL SCIENTIFIC AND TECHNICAL AUDIT — AZAMGARH LULC PROJECT

**Audit Date:** December 11, 2026  
**Project:** AI-Based Spatio-Temporal Land Use / Land Cover (LULC) Classification, Change Detection & Future Prediction for Azamgarh District, Uttar Pradesh, India  
**Official Study Area Baseline:** 4,054.00 km² (BBox: `[82.80°E, 25.70°N, 83.65°E, 26.35°N]`, Target CRS: `EPSG:32644`)  
**Audit Principle:** Passing offline tests does **not** equate to live satellite completion. All synthetic vs. live gaps are reported transparently below.

---

## 1. Verified Research References & PDF Reconciliation

All **15 selected research papers** in `docs/selected_research_papers.md` and `docs/research_comparison.csv` were audited against actual publication records:
1. **Resolving PDF Inconsistencies:**
   - **Kumar & Tiwari:** The original reference PDF (`Azamgarh_LULC_Research_Papers_and_Data_Links.pdf`) listed `2022`, whereas the official *National Geographical Journal of India* (NGJI) publication record is **September 2017, Vol. 63, Issue 3, pp. 39–50**. This discrepancy is documented in `docs/selected_research_papers.md`.
   - **Singh & Singh (2024):** Listed in the original PDF as an unverified literature lead (*"Treat as a lead for literature search until the full publication record, journal and PDF are independently verified"*). Excluded from the final 15 verified papers to preserve citation integrity.
   - **Ajmal & Jamal (2023) & Ajmal et al. (2026):** Confirmed as **Azamgarh City** studies (municipal/urban extent), explicitly separated from **Azamgarh District** (4,054 km²) conclusions.
2. **Original 5-Page PDF Preservation:** The exact original PDF (`46,044 bytes`, 35 embedded `/URI` links) is stored at `dashboard/assets/Azamgarh_LULC_Research_Papers_and_Data_Links.pdf` and embedded verbatim in `dashboard/pages/page_research_papers_and_data_sources.py` with clickable links and download button.

---

## 2. Actual Satellite Processing Status (Google Earth Engine)

| Component | Status | Verification Evidence |
|---|---|---|
| `.env` Configuration | **Not Configured** | `src.data.gee_init.check_env_file()` returns `(False, '.../.env')` |
| Earth Engine Authentication | **Unauthenticated** | `src.data.gee_init.is_authenticated()` returns `False` |
| Phase 0 Live Audit (`data/outputs/audit/`) | **Pending Live Run** | Directory is empty (`[]`); `python -m src.data.data_audit` not yet run |
| Live Sentinel-2 / Cloud Score+ Export | **Pending Live Run** | `python src/pipeline.py --mode live` requires authenticated GCP `EE_PROJECT` |

**Conclusion:** No live Sentinel-2 satellite composites or FAO GAUL geometries have been exported in this offline environment.

---

## 3. Historical (2019, 2022) & Present (2025, 2026) Results

All classified rasters currently in `data/outputs/classified/` (`lulc_map_2019.npy/.tif`, `lulc_map_2022.npy/.tif`, `lulc_map_2025.npy/.tif`) carry `is_synthetic: true` in `data/outputs/provenance.json`:

| Class | 2019 (Synthetic) | 2022 (Synthetic) | 2025 (Synthetic) | 2026 (Live Present) |
|---|---|---|---|---|
| **1. Agriculture / Cropland** | 2,920.10 km² (72.03%) | 2,831.31 km² (69.84%) | 2,752.26 km² (67.89%) | **Unavailable Offline** |
| **2. Vegetation** | 410.26 km² (10.12%) | 410.26 km² (10.12%) | 410.26 km² (10.12%) | **Unavailable Offline** |
| **3. Water Bodies** | 121.62 km² (3.00%) | 121.62 km² (3.00%) | 121.62 km² (3.00%) | **Unavailable Offline** |
| **4. Built-up Areas** | 510.80 km² (12.60%) | 599.59 km² (14.79%) | 678.64 km² (16.74%) | **Unavailable Offline** |
| **5. Barren / Open Land** | 91.22 km² (2.25%) | 91.22 km² (2.25%) | 91.22 km² (2.25%) | **Unavailable Offline** |

- **2026 Status:** Insufficient / unavailable offline. The dashboard explicitly displays **"2026 Data Not Available"** and **never** relabels 2025 as 2026.

---

## 4. Future Predictions (2030 & 2035)

- **Dynamic Calculation:** Computed via `src/models/prediction.py` using empirical Markov transition matrices, 5 × 5 Moore neighborhood Cellular Automata spatial allocation, and distance-transform suitability layers (`compute_spatial_suitability`) across three exploratory scenarios (`baseline`, `urban_expansion`, `conservation`).
- **2030 Baseline Output (`predicted_map_2030.npy/.tif`):** Agriculture `2,577.53 km² (63.58%)`, Built-up `853.37 km² (21.05%)`, Vegetation `410.26 km² (10.12%)`, Water `121.62 km² (3.00%)`, Barren `91.22 km² (2.25%)`.
- **2035 Baseline Output (`predicted_map_2035.npy/.tif`):** Dynamically simulated 10-year horizon conserving total `4,054.00 km²`.
- **Scientific Framing:** Labeled **"MODEL-BASED EXPLORATORY PROJECTION — NOT ACTUAL SATELLITE OBSERVATION"** and **"DEMONSTRATION / SYNTHETIC CA-MARKOV PREDICTION"** when derived from synthetic baselines.

---

## 5. Validation & Backtesting Results (Synthetic Fixture)

- **Random Forest Validation (`accuracy_metrics.json`, `is_synthetic: true`):**
  - Overall Accuracy (OA): **92.75%** ($N = 193$ spatially blocked validation samples)
  - Cohen's Kappa ($\kappa$): **0.909**
  - Olofsson et al. (2014) Area-Adjusted OA: **97.27%**
- **CA-Markov Historical Backtesting (`2019 -> 2022` predicting `2025`, `backtest_results.json`):**
  - Overall Spatial Agreement: **95.72%**
  - Cohen's Kappa: **0.9148**
  - Figure of Merit (FoM): **0.0161**

---

## 6. Issues Identified & Fixed During Final Audit

1. **Removed Simulated `rng.normal` NDVI Mosaic & Hotspot (`dashboard/pages/page4_vegetation.py`):** Replaced random normal NDVI generation with an explicit check for real `ndvi_{year}.npy` files and actual Vegetation class (class 2) 2019→2025 transition accounting.
2. **Eliminated Hardcoded Overview KPIs & Donut Chart (`dashboard/pages/page1_overview.py`):** Replaced hardcoded `~74%` / `74.2%` / `88.4%` values with dynamic calculations from loaded rasters and validation metrics.
3. **Removed Hardcoded Accuracy & Category Prose (`dashboard/pages/page6_accuracy.py`, `dashboard/pages/page_agriculture.py`, `dashboard/data_loader.py`):** Replaced static fallback numbers (`88.4%`, `750`, `+167.8 km²`, `2,920.1 km²`) with dynamic calculations and added the Olofsson (2014) table to `page6_accuracy.py`.
4. **Added CA-Markov Suitability & Scenarios (`src/models/prediction.py`, `dashboard/pages/page_future_predictions.py`):** Implemented `Baseline`, `Urban Expansion`, and `Conservation` scenarios for 2030 & 2035.

---

## 7. Remaining Limitations & Exact List of Incomplete Tasks

The following tasks **cannot** be completed offline without user Google Earth Engine credentials and independent reference data:
1. **Configure `.env` & Authenticate GEE:** Create `.env` with `EE_PROJECT` and run `earthengine authenticate`.
2. **Execute Live Phase 0 Audit:** Run `python -m src.data.data_audit` to retrieve actual FAO GAUL Azamgarh geometry and 2016–2026 Sentinel-2 Cloud Score+ scene counts.
3. **Collect Photo-Interpreted Ground Truth:** Independently interpret historical/present reference points across 5 km × 5 km blocks (dual-interpreter protocol) in `data/labels/`.
4. **Execute Live Classification & Export:** Run `python src/pipeline.py --mode live` to replace synthetic rasters and synthetic validation metrics with empirical Sentinel-2 outputs.
5. **Assess Live 2026 Completeness:** Determine from the live Phase 0 audit whether 2026 has sufficient cloud-free Rabi/post-monsoon scenes for full district mapping.
