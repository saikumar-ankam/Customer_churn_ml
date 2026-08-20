import pandas as pd
import numpy as np

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def clean_data(df):
    """
    Clean customer churn dataset.
    """

    df = df.copy()

    # Convert blank TotalCharges to NaN
    df["TotalCharges"] = df["TotalCharges"].replace(" ", np.nan)

    # Convert TotalCharges to numeric
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    # Remove missing TotalCharges rows
    df = df.dropna(subset=["TotalCharges"])

    return df




import pandas as pd
import numpy as np

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def clean_data(df):
    """
    Clean customer churn dataset.
    """

    df = df.copy()

    # Convert blank TotalCharges to NaN
    df["TotalCharges"] = df["TotalCharges"].replace(" ", np.nan)

    # Convert TotalCharges to numeric
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    # Remove missing TotalCharges rows
    df = df.dropna(subset=["TotalCharges"])

    return df




def create_preprocessor(X):
    """
    Create preprocessing pipeline for numerical
    and categorical features.
    """

    numerical_cols = X.select_dtypes(
        include=["int64", "float64"]
    ).columns

    categorical_cols = X.select_dtypes(
        include=["object"]
    ).columns

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "num",
                StandardScaler(),
                numerical_cols
            ),
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_cols
            )
        ]
    )

    return preprocessor



import pandas as pd
import numpy as np

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def clean_data(df):
    """
    Clean customer churn dataset.
    """

    df = df.copy()

    # Convert blank TotalCharges to NaN
    df["TotalCharges"] = df["TotalCharges"].replace(" ", np.nan)

    # Convert TotalCharges to numeric
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

    # Remove missing TotalCharges rows
    df = df.dropna(subset=["TotalCharges"])

    return df


def create_preprocessor(X):
    """
    Create preprocessing pipeline for numerical
    and categorical features.
    """

    numerical_cols = X.select_dtypes(
        include=["int64", "float64"]
    ).columns

    categorical_cols = X.select_dtypes(
        include=["object"]
    ).columns

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "num",
                StandardScaler(),
                numerical_cols
            ),
            (
                "cat",
                OneHotEncoder(handle_unknown="ignore"),
                categorical_cols
            )
        ]
    )

    return preprocessor