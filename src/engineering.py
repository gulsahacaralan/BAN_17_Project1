def apply_features(df):
    # Sayısal sütunları temizle
    df = df.copy()
    # Feature 1: Toplam Metrekare
    df['TotalSF'] = df['TotalBsmtSF'] + df['1stFlrSF'] + df['2ndFlrSF']
    # Feature 2: Evin Yaşı
    df['HouseAge'] = df['YrSold'] - df['YearBuilt']
    
    # Model için gerekli sütunlar
    features = ['TotalSF', 'HouseAge', 'GrLivArea', 'FullBath']
    target = 'SalePrice'
    
    return df[features + [target]].fillna(0)