import numpy as np
import pandas as pd
import pandera as pa
from pybaselines import Baseline
import matplotlib.pyplot as plt
import scipy.stats as stats
import scipy.signal as signal
import streamlit as st
import pytest

def main():

    # Reading the CSV
    ftirfile = st.file_uploader("Upload your FTIR data file", type=["csv"])
    if not ftirfile:
        chemical = input("Enter the chemical name: ")
        ftirdata = pd.read_csv(f"raw/{chemical}.csv", skiprows=1)
    elif ftirfile:
        ftirdata = pd.read_csv(ftirfile, skiprows=1)
        chemical = ftirfile.name.split(".")[0]
    wavelength = ftirdata.iloc[:, [0]]
    absorbance = ftirdata.iloc[:, [1]]
    if ftirdata.columns[1] == "%T":
        ftirdata = ftirdata.rename(columns={"%T": "A"})
        absorbance = ftirdata.iloc[:, [1]]
        ftirdata["A"] = 2 - np.log10(ftirdata["A"])

    # Data validation
    if wavelength.isnull().values.any() or absorbance.isnull().values.any():
        raise ValueError("Data contains NaN values. Please check the input file.")
    for item in absorbance["A"]:
        if not isinstance(item, (int, float)):
            raise ValueError("Absorbance values must be numeric.")
        if item < 0:
            raise ValueError("Absorbance values must be positive.")
    for item in wavelength["cm-1"]:
        if not isinstance(item, (int, float)):
            raise ValueError("Wavelength values must be numeric.")
        if item > 4000 or item < 400:
            raise ValueError("Wavelength values must be between 400 and 4000.")

    # Pre-processing
    baseline_fitter = Baseline(x_data=wavelength["cm-1"].values)
    baseline, params = baseline_fitter.airpls(absorbance["A"].values)
    absorbance["A"] = absorbance["A"] - baseline
    absorbance["A"] = signal.savgol_filter(absorbance["A"].values, 11, 3)
    answer = input("Do you wish to normalize the data? (y/n): ")
    if answer.lower() == "y":
        absorbance["A"] = absorbance["A"] / np.sqrt(np.sum(np.square(absorbance["A"].values)))
    save_answer = input("Do you wish to save the processed data? (y/n): ")
    if save_answer.lower() == "y":
        ftirdata.to_csv(f"processed/{chemical}_processed.csv", index=False)
        print(f"Processed data saved as processed/{chemical}_processed.csv")

    # Visualization
    if not ftirfile:
        ftirgraph = ftirdata.plot(x="cm-1", y="A", kind="line", legend=False)
        ftirgraph.xaxis.set_inverted(True)
        plt.xlabel("Wavelength (cm⁻¹)")
        plt.ylabel("Absorbance")
        plt.title(f"FTIR Spectrum of {chemical}")
        plt.show()
    elif ftirfile:
        ftirgraph = st.line_chart(
            data=ftirdata, x="cm-1", y="A", x_label="Wavelength (cm⁻¹)", y_label="Absorbance"
        )
        ftirgraph.xaxis.set_inverted(True)

if __name__ == "__main__":
    main()