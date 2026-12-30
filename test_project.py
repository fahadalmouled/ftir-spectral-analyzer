import pytest
import FTIR_Spectrum_Analyzer as FTA

def test_read_csv():
    # Test with a sample CSV file
    import pandas as pd
    from io import StringIO
    from textwrap import dedent

    csv_data = dedent("""\
    FTIR Spectrum Data
    Wavenumber,Absorbance
    4000,0.1
    3500,0.2
    3000,0.3
    """)
    ftirfile = StringIO(csv_data)
    ftirdata = FTA.read_csv(ftirfile)
    
    assert isinstance(ftirdata, pd.DataFrame)
    assert list(ftirdata.columns) == ["Wavenumber", "Absorbance"]
    assert len(ftirdata) == 3

def test_validate_data():
    import pandas as pd

    # Valid data
    valid_data = pd.DataFrame({
        "cm-1": [4000, 3500, 3000],
        "A": [0.1, 0.2, 0.3]
    })
    FTA.validate_data(valid_data)  # Should not raise an error

    # Invalid data with NaN
    invalid_data_nan = pd.DataFrame({
        "cm-1": [4000, None, 3000],
        "A": [0.1, 0.2, 0.3]
    })
    with pytest.raises(ValueError):
        FTA.validate_data(invalid_data_nan)

    # Invalid data with negative absorbance
    invalid_data_negative = pd.DataFrame({
        "cm-1": [4000, 3500, 3000],
        "A": [0.1, -0.2, 0.3]
    })
    with pytest.raises(ValueError):
        FTA.validate_data(invalid_data_negative)

    # Invalid data with out-of-range wavenumber
    invalid_data_out_of_range = pd.DataFrame({
        "cm-1": [5000, 3500, 3000],
        "A": [0.1, 0.2, 0.3]
    })
    with pytest.raises(ValueError):
        FTA.validate_data(invalid_data_out_of_range)

def test_process_and_visualize():
    import pandas as pd
    import numpy as np

    # Sample data
    ftirdata = pd.DataFrame({
        "cm-1": np.linspace(400, 4000, 100),
        "A": np.random.rand(100)
    })
    chemical = "SampleChemical"

    # Call the function
    ftirgraph = FTA.process_and_visualize(ftirdata, chemical)

    # Check if the output is a Plotly figure
    assert hasattr(ftirgraph, 'to_html')  # Plotly figures have this method