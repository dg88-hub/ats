import pytest
import pandas as pd

@pytest.mark.etl
def test_etl_data_transformation():
    """
    Verify that raw data is correctly transformed into the target schema.
    """
    # Mock Raw Data
    raw_data = pd.DataFrame({
        'price_string': ['$10.00', '$20.50'],
        'date_str': ['2023-01-01', '2023-01-02']
    })

    # Transformation Logic (Unit under test)
    def transform(df):
        df['price'] = df['price_string'].replace(r'[\$,]', '', regex=True).astype(float)
        df['date'] = pd.to_datetime(df['date_str'])
        return df

    target_data = transform(raw_data)

    # Assertions
    assert target_data['price'].dtype == 'float64'
    assert target_data['price'].sum() == 30.50
