import numpy as np
import pandas as pd
import pandera as pa
from pandera import Column, Check
import matplotlib.pyplot as plt
import scipy.stats as stats
import streamlit as st
import pytest

def main():
    chemical = input("Enter the chemical name: ")
    ftirdata = pd.read_csv(f"data/{chemical}.csv")
    ftirdata = ftirdata.rename(columns={0: "Wavelength"})
    wavelength = ftirdata.iloc[0:, [0]]
    TorA = ftirdata.iloc[0:, [1]]
    # Implement data validation using pandera and change the columns to have the correct data types

if __name__ == "__main__":
    main()