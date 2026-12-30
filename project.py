import numpy as np
import pandas as pd
from pybaselines import Baseline
import plotly.express as px
import plotly.graph_objects as go
import scipy.signal as signal
import streamlit as st

def main():
    st.set_page_config(page_title="FTIR Spectrum Analyzer", layout="wide", page_icon=":microscope:")
    st.title("FTIR Spectrum Analyzer")
    st.write("This application allows you to analyze FTIR spectra by uploading a CSV file containing wavenumber and absorbance data.")
    st.link_button(label="Download Raw Data", url="https://figshare.com/ndownloader/articles/24593022/versions/1")
    ftirfile = st.file_uploader("Upload your FTIR data file", type=["csv"])
    if ftirfile is None:
        st.info("Please upload a CSV file to proceed.")
        st.stop()
    ftirdata = read_csv(ftirfile)
    validate_data(ftirdata)
    chemical = ftirfile.name.split(".")[0]
    ftirgraph = process_and_visualize(ftirdata, chemical)
    st.plotly_chart(ftirgraph)
    st.download_button(label="Download Processed Data", data=ftirdata.to_csv(index=False), file_name=f"{chemical}_processed.csv", mime="text/csv")

def read_csv(file):
    ftircsv = pd.read_csv(file, skiprows=1)
    if ftircsv.columns[1] == "%T":
        ftircsv = ftircsv.rename(columns={"%T": "A"})
        ftircsv["A"] = 2 - np.log10(ftircsv["A"])
    return ftircsv

def validate_data(ftirdata):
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

def process_and_visualize(ftirdata, chemical):
    # Processing
    baseline_fitter = Baseline(x_data=ftirdata["cm-1"].values)
    baseline, params = baseline_fitter.airpls(ftirdata["A"].values)
    ftirdata["A"] = ftirdata["A"] - baseline
    ftirdata["A"] = signal.savgol_filter(ftirdata["A"].values, 11, 3)
    normalize = st.toggle(label="Do you wish to normalize the data?", value=False, key="normalize")
    if normalize:
        ftirdata["A"] = ftirdata["A"] / np.sqrt(np.sum(np.square(ftirdata["A"].values)))
    convert_absorbance = st.toggle(label="Do you wish to convert absorbance to transmittance?", value=False, key="convert_absorbance")
    if convert_absorbance:
        ftirdata["A"] = 100 * (10 ** (-ftirdata["A"]))

    # Visualization
    ftirgraph = px.line(ftirdata, x="cm-1", y="A", title=f"FTIR Spectrum of {chemical}", labels={"cm-1": "Wavenumber (cm⁻¹)", "A": "Absorbance"}, render_mode="svg")    
    peaks, _ = signal.find_peaks(ftirdata["A"].values, prominence=0.02)
    if convert_absorbance:
        ftirgraph.update_yaxes(title_text="Transmittance (%)")
        valleys, _ = signal.find_peaks(-ftirdata["A"].values, prominence=0.02)
        ftirgraph.add_trace(go.Scatter(x=ftirdata["cm-1"].values[valleys], y=ftirdata["A"].values[valleys], mode="markers", name="Valleys"))
    if not convert_absorbance:
        ftirgraph.add_trace(go.Scatter(x=ftirdata["cm-1"].values[peaks], y=ftirdata["A"].values[peaks], mode="markers", name="Peaks"))
    ftirgraph.update_xaxes(autorange="reversed")
    return ftirgraph

if __name__ == "__main__":
    main()