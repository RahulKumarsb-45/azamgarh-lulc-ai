# Detailed Literature Review: Azamgarh LULC Classification, Change Detection & Future Prediction

This literature review synthesizes **15 verified peer-reviewed studies**—comprising **12 recent studies published between 2022 and 2026** (11 from 2023–2026) and **3 essential foundational standards**—to support the **Azamgarh District AI-Based LULC Monitoring & Prediction System**.

---

## 1. Historical & Present-Day Land-Use Analysis in Azamgarh and Uttar Pradesh

### 1.1 Azamgarh City Studies (Distinguished from District Scale)
Recent peer-reviewed studies specifically focused on Azamgarh examine the **Azamgarh City** urban core:
- **Ajmal & Jamal (2023)** mapped LULC dynamics in Azamgarh City and integrated GIS Water Quality Index (WQI) interpolation, demonstrating that rapid built-up expansion correlates with localized drinking water quality stress.
- **Ajmal et al. (2026)** analyzed Urban Green Space (UGS) fragmentation and NDVI patterns in Azamgarh City, documenting how impervious built-up surfaces replace urban tree cover and generate environmental externalities.
- **Scale Distinction:** Both studies provide essential local evidence of urbanization in Azamgarh's municipal center, but their city boundaries represent only a small fraction of **Azamgarh District (4,054 km²)**, which is predominantly rural and agricultural.

### 1.2 Uttar Pradesh & Indo-Gangetic Basin Studies (2023–2026)
Recent district- and basin-scale studies across Uttar Pradesh and the Gangetic plain establish consistent regional dynamics:
- **Kumar & Agrawal (2023)** analyzed multi-decadal LULC change in Prayagraj District (eastern Uttar Pradesh) using Landsat imagery and MLP-Markov forecasting (to 2030 and 2035+), confirming sustained conversion of cropland and open land into built-up settlements.
- **Singh et al. (2024)** modeled the Hindon River Basin in western Uttar Pradesh (1990–2020 baseline, projected to 2030–2050 via CA-Markov), reporting steady agricultural contraction (~60.9% toward ~54% by 2050) and continuous urban expansion.
- **Khan & Khan (2025)** applied CA-ANN modeling in Lucknow City, Uttar Pradesh, quantifying radial and highway-corridor built-up growth and urban heat island impacts.
- **Roy et al. (2024/2026)** integrated **Random Forest** on Google Earth Engine with **NDVI, NDBI, NDWI/MNDWI, and BSI** and **CA-Markov** simulation across the Ganges alluvial tract of Eastern India—directly validating our end-to-end Gangetic ML + CA-Markov pipeline.

---

## 2. Sentinel-2 Classification, Spectral Indices & Spatial Validation (2022–2026)

### 2.1 Multispectral Imagery & Cloud Screening
- **Srivastava et al. (2026)** benchmarked Sentinel-2 MSI against Landsat OLI across diverse landscapes using supervised ML classifiers, confirming that 10–20 m Sentinel-2 reduces mixed-pixel errors relative to 30 m Landsat.
- **Suman et al. (2026)** demonstrated multi-temporal Sentinel-2 (2017–2025) Random Forest classification in Haridwar (Upper Ganga Plain) using **NDVI, NDBI, NDWI, and MNDWI**, successfully separating water bodies, vegetation phenology, and built-up growth.
- **Pasquarella et al. (2023)** introduced **Cloud Score+** (`GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED`), a continuous cloud/shadow usability score (`cs_cdf >= 0.60`) that outperforms legacy QA60/SCL masks in monsoon-affected regions.
- **Brown et al. (2022)** introduced **Dynamic World V1** (`GOOGLE/DYNAMICWORLD/V1`), providing 10 m Sentinel-2 class probabilities for stratified sampling guidance (not ground truth).

### 2.2 Random Forest, Spatial Cross-Validation & Accuracy Standards
- **Shruthi et al. (2026)** compared Random Forest, SVM, GTB, and CART on Google Earth Engine with Sentinel-2 and spectral indices in Kolar District, India, finding Random Forest achieved top accuracy (98% OA, $\kappa = 0.97$).
- **Shandu et al. (2025/2026)** demonstrated the necessity of **spatial block cross-validation** with Sentinel-2 Random Forest classification in heterogeneous landscapes to eliminate spatial autocorrelation leakage.
- **Three Essential Foundational Standards:** **Breiman (2001)** provides the underlying Random Forest algorithm; **Olofsson et al. (2014)** prescribes area-proportion weighted error matrices with 95% confidence intervals to remove pixel-counting bias; and **Pontius et al. (2008)** establishes three-map historical backtesting and the Figure of Merit (FoM) to evaluate true land-change prediction skill beyond persistence.

---

## References (APA 7th Edition — 12 Recent + 3 Foundational)

### Recent Research Papers (2022–2026)
1. Ajmal, U., & Jamal, S. (2023). A remote sensing and GIS-based approach for assessment of drinking water quality and its association with LULC in Azamgarh City, India. In *Advancements in Urban Environmental Studies: Application of Geospatial Techniques* (pp. 1–18). Springer.
2. Ajmal, U., Saqib, M., Jamal, S., Ali, M. B., Ahmad, W. S., & Ali, M. A. (2026). Analysis of urban green space distribution patterns and associated environmental externalities in Azamgarh city, India. *Discover Cities*. https://doi.org/10.1007/s44327-026-00315-y
3. Brown, C. F., et al. (2022). Dynamic World, near real-time global 10 m land use land cover mapping. *Scientific Data*, 9, 251. https://doi.org/10.1038/s41597-022-01307-4
4. Khan, D., & Khan, N. (2025). Modelling urban future: Integrating CA-ANN model for comprehensive understanding of land use, land cover changes, and temperature dynamics in Lucknow City, India. *Geology, Ecology, and Landscapes*. https://doi.org/10.1080/24749508.2025.2524207
5. Kumar, V., & Agrawal, S. (2023). A multi-layer perceptron–Markov chain based LULC change analysis and prediction using remote sensing data in Prayagraj district, India. *Environmental Monitoring and Assessment*, 195, Article 619. https://doi.org/10.1007/s10661-023-11205-w
6. Pasquarella, V. J., Brown, C. F., Czerwinski, W., & Rucklidge, W. J. (2023). Comprehensive quality assessment of optical satellite imagery using weakly supervised video learning. In *Proceedings of the IEEE/CVF CVPRW* (pp. 2068–2077). https://doi.org/10.1109/CVPRW59228.2023.00206
7. Roy, K. C., Soren, D. D. L., & Biswas, B. (2026). Land-use/cover change and future prediction by integrating the ML techniques of random forest and CA-Markov chain model of the Ganges alluvial tract of Eastern India. *Environment, Development and Sustainability*. https://doi.org/10.1007/s10668-024-05545-x
8. Shandu, I. D., Xulu, S., & Gebreslasie, M. (2025). Enhancing land cover classification in the heterogeneous landscape by integrating auxiliary data with Sentinel-2 imagery using the random forest algorithm. *Frontiers in Remote Sensing*. https://doi.org/10.3389/frsen.2025.1697897
9. Shruthi, R. G., Patil, N. S., Nivedita, G. R., & Patil, V. (2026). Machine learning-based land use/land cover classification using Google Earth Engine: A case study of Kolar District, India. *Case Studies in the Environment*. https://doi.org/10.1525/cse.2026.2817061
10. Singh, R., Rai, S. C., Mishra, P. K., Abdelrahman, K., & Fnais, M. S. (2024). Analysis and future projections of land use and land cover changes in the Hindon River Basin, India using the CA-Markov model. *Sustainability*, 16(23), 10722. https://doi.org/10.3390/su162310722
11. Srivastava, A., et al. (2026). Evaluation of Sentinel-2 MSI and Landsat OLI data for land use and land cover classification across diverse geospatial regions using supervised machine learning classifiers. *Geodesy and Cartography*, 52(2), 99–108. https://doi.org/10.3846/gac.2026.22919
12. Suman, S., Rawat, A., & Kumar, A. (2026). Probabilistic multi-temporal land use and land cover change analysis using Random Forest and Sentinel-2 data in Haridwar, India. *Journal of Geomatics*, 20(2). https://doi.org/10.58825/jog.2026.20.2.320

### Foundational Methodological References (Maximum 3)
13. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324
14. Olofsson, P., Foody, G. M., Herold, M., Stehman, S. V., Woodcock, C. E., & Wulder, M. A. (2014). Good practices for estimating area and assessing accuracy of land change. *Remote Sensing of Environment*, 148, 42–57. https://doi.org/10.1016/j.rse.2014.02.015
15. Pontius, R. G., Jr., et al. (2008). Comparing the input, output, and validation maps for several models of land change. *The Annals of Regional Science*, 42(1), 11–37. https://doi.org/10.1007/s00168-007-0138-2
