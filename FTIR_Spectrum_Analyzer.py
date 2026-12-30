import numpy as np
import pandas as pd
import pandera as pa
from pybaselines import Baseline
import matplotlib.pyplot as plt
import scipy.stats as stats
import plotly.express as px
import plotly.graph_objects as go
import scipy.signal as signal
import streamlit as st
import pytest

def main():

    # Reading the CSV
    ftirfile = st.file_uploader("Upload your FTIR data file", type=["csv"])
    if ftirfile is None:
        st.info("Please upload a CSV file to proceed.")
        st.stop()
    ftirdata = pd.read_csv(ftirfile, skiprows=1)
    chemical = ftirfile.name.split(".")[0]
    if ftirdata.columns[1] == "%T":
        ftirdata = ftirdata.rename(columns={"%T": "A"})
        ftirdata["A"] = 2 - np.log10(ftirdata["A"])

    # Data validation
    if ftirdata["cm-1"].isnull().values.any() or ftirdata["A"].isnull().values.any():
        raise ValueError("Data contains NaN values. Please check the input file.")
    for item in ftirdata["A"]:
        if not isinstance(item, (int, float)):
            raise ValueError("Absorbance values must be numeric.")
        if item < 0:
            raise ValueError("Absorbance values must be positive.")
    for item in ftirdata["cm-1"]:
        if not isinstance(item, (int, float)):
            raise ValueError("Wavenumber values must be numeric.")
        if item > 4000 or item < 400:
            raise ValueError("Wavenumber values must be between 400 and 4000.")

    # Pre-processing
    baseline_fitter = Baseline(x_data=ftirdata["cm-1"].values)
    baseline, params = baseline_fitter.airpls(ftirdata["A"].values)
    ftirdata["A"] = ftirdata["A"] - baseline
    ftirdata["A"] = signal.savgol_filter(ftirdata["A"].values, 11, 3)
    normalize = st.toggle(label="Do you wish to normalize the data?", value=False, key="normalize")
    if normalize:
        ftirdata["A"] = ftirdata["A"] / np.sqrt(np.sum(np.square(ftirdata["A"].values)))

    # Visualization
    ftirgraph = px.line(ftirdata, x="cm-1", y="A", title=f"FTIR Spectrum of {chemical}", labels={"cm-1": "Wavenumber (cm⁻¹)", "A": "Absorbance"}, render_mode="svg")
    peaks, _ = signal.find_peaks(ftirdata["A"].values, prominence=0.02)
    ftirgraph.add_trace(go.Scatter(x=ftirdata["cm-1"].values[peaks], y=ftirdata["A"].values[peaks], mode="markers", name="Peaks"))
    ftirgraph.update_xaxes(autorange="reversed")
    st.plotly_chart(ftirgraph)
    st.download_button(label="Download Processed Data", data=ftirdata.to_csv(index=False), file_name=f"{chemical}_processed.csv", mime="text/csv")

if __name__ == "__main__":
    main()