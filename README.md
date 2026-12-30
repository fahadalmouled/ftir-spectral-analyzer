# FTIR Spectrum Analyzer
The FTIR Spectrum Analyzer is a Python-based application designed to process, analyze, and visualize Fourier Transform Infrared (FTIR) spectroscopy data. It provides users with an accessible interface for applying spectral preprocessing techniques, examining experimental measurements, and exporting resulting spectra.

[**Launch Application**](https://ftir-spectra-analyzer.streamlit.app/)

## Overview
FTIR spectroscopy can be used to analyze the response of materials to infrared light at various wavenumbers. However, FTIR data may suffer from ‘baseline’ variation and noise, thus making the analysis and comparison of data more challenging. Several methods have been implemented within this application to assist with analyzing FTIR data.

Users can import FTIR data (from CSV files) and choose methods to process this data. Processed FTIR data can then be displayed. For data to be analyzed using this application, CSV files should conform to a specified format. Example data is available to allow users to test the application, without needing access to an FTIR spectrometer.

## Features
- **CSV Import:** Import experimental FTIR data containing wavenumber and absorbance or transmittance measurements.
- **Baseline Correction:** Apply Adaptive Iteratively Reweighted Penalized Least Squares (AirPLS).
- **Noise Reduction:** Apply Savitzky-Golay filtering to reduce high-frequency noise.
- **Spectral Normalization:** Apply L2 normalization to facilitate comparisons between spectra.
- **Absorbance/Transmittance Conversion:** Convert between absorbance and transmittance.
- **Visualization:** Display interactive spectral plots.
- **Data Export:** Download processed spectra as CSV files.

## Libraries:
- Pandas
- NumPy
- SciPy
- PyBaselines
- Streamlit
- Plotly

## Input Data
The application accepts CSV files containing wavenumber measurements (cm⁻¹) and corresponding absorbance or transmittance values. Example datasets are provided for testing.

## Future Development
- Simultaneous processing and comparison of multiple spectra.
- Automated peak identification.
- Improved compatibility with different FTIR instrument export formats.

This project is currently under development.

## Data Attribution
Sample FTIR datasets used in this project were obtained from:
Material Characterization (2024). *FTIR raw data files*. Figshare. https://doi.org/10.6084/m9.figshare.24593022.v1
Licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
