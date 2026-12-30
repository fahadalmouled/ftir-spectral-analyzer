# ftir-spectral-analyzer

#### Video Demo:

[Insert video demonstration link]

#### Description:

The FTIR Spectrum Analyzer is a application designed to process, analyze, and visualize Fourier Transform Infrared (FTIR) spectroscopy data. The project aims to simplify the processing of experimental spectral measurements and provide an accessible workflow for interpreting FTIR results.

FTIR spectroscopy is commonly used to characterize materials by measuring their interaction with infrared radiation across different wavenumbers. However, experimental spectra can contain baseline drift and measurement noise, making interpretation and comparisons between samples more difficult. This application addresses these challenges by incorporating several spectral preprocessing techniques into an interactive interface.

Users can upload CSV files exported from FTIR instruments, select preprocessing options, and visualize the resulting spectra. To maintain consistency during data processing, the application expects uploaded datasets to follow a standardized CSV format. Sample datasets are also provided so users can explore the application's functionality without requiring access to an FTIR instrument.

#### Data Processing:

The application uses Pandas to import and organize experimental measurements into structured DataFrames. Wavenumber measurements are associated with their corresponding absorbance or transmittance values, allowing subsequent processing operations to be performed efficiently. NumPy is also used for numerical computations involved in spectral preprocessing.

**Baseline Correction**

Baseline correction is implemented using the Adaptive Iteratively Reweighted Penalized Least Squares (AirPLS) algorithm through the PyBaselines library. The algorithm estimates the underlying baseline of a spectrum, which is subsequently subtracted from the original measurements. I selected this method to address baseline variations without requiring manual baseline selection for every dataset.

**Noise Reduction**

The application uses Savitzky-Golay filtering, implemented through SciPy, to reduce high-frequency noise while preserving important spectral characteristics. I selected a window length of 11 data points and a third-degree polynomial to estimate the smoothed values. These parameters provide a balance between noise reduction and the preservation of relevant spectral features.

**Spectral Normalization**

An optional L2 normalization feature allows users to scale absorbance spectra to a unit Euclidean norm. Each measurement is divided by the square root of the sum of squared absorbance values across the entire spectrum. I chose this method to facilitate comparisons of relative spectral profiles between samples while reducing differences in overall spectral magnitude.

**Transmittance and Absorbance Conversion**

The application also supports conversion between transmittance and absorbance using their mathematical relationship:

A = -log10(T)

Where T represents fractional transmittance. This provides flexibility when working with datasets exported in different spectral representations.

#### Interface and Visualization:

Streamlit is used to create the interactive application interface, while Plotly generates the spectral visualizations. I chose Streamlit because it allows Python-based applications to have an interactive web interface without requiring extensive frontend development.

The interface includes a CSV uploader, a link to sample datasets, and optional preprocessing controls for normalization and transmittance conversion. Users can adjust these settings and observe the resulting spectrum, making it easier to understand how individual preprocessing operations affect experimental measurements.

The resulting FTIR spectrum is displayed with wavenumbers on the horizontal axis in descending order and absorbance on the vertical axis, following conventional FTIR plotting standards. Relevant spectral peaks are also highlighted to facilitate interpretation. Users can subsequently download the processed dataset as a CSV file for further analysis using other scientific software.

#### Future Development:

Potential improvements include batch processing multiple datasets, comparing spectra from different samples, exporting comparison plots, implementing additional preprocessing algorithms, and expanding peak identification capabilities. Further development could also introduce more flexible CSV input validation to accommodate datasets exported from different FTIR instruments.
