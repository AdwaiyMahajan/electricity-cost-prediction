import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def preprocess_data(df, training=True, scaler=None, columns=None):

    # log transform skewed continuous features
    df['resident count'] = np.log1p(df['resident count'])
    df['site area'] = np.log1p(df['site area'])
    df['water consumption'] = np.log1p(df['water consumption'])

    X = df.drop("electricity cost", axis=1, errors='ignore')

    # one-hot encoding for categorical feature
    X = pd.get_dummies(X, columns=["structure type"])

    # scale all continuous/integer features
    numerical_cols = [
        'site area',
        'water consumption',
        'recycling rate',
        'utilisation rate',
        'air qality index',
        'issue reolution time',
        'resident count',
    ]

    if training:

        scaler = StandardScaler()

        X[numerical_cols] = scaler.fit_transform(
            X[numerical_cols]
        )

        return X, scaler, X.columns.tolist()

    else:

        X = X.reindex(columns=columns, fill_value=0)

        X[numerical_cols] = scaler.transform(
            X[numerical_cols]
        )

        return X
