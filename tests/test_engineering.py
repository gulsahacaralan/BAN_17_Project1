import pandas as pd
from src.engineering import apply_features

def test_calculation_logic():
    test_df = pd.DataFrame({
        'TotalBsmtSF': [100], '1stFlrSF': [100], '2ndFlrSF': [100],
        'YrSold': [2020], 'YearBuilt': [2000], 'GrLivArea': [200], 'FullBath': [2], 'SalePrice': [250000]
    })
    result = apply_features(test_df)
    assert result['TotalSF'].iloc[0] == 300
    assert result['HouseAge'].iloc[0] == 20