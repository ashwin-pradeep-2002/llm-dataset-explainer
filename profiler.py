import pandas as pd

def profile_dataset(df: pd.DataFrame) -> dict:
    profile = {}

    profile["shape"] = df.shape
    profile["columns"] = list(df.columns)

    profile["dtypes"] = df.dtypes.astype(str).to_dict()

    profile["missing_values"] = df.isnull().sum().to_dict()

    profile["numeric_summary"] = df.describe().to_dict()

    profile["categorical_summary"] = {
        col: df[col].value_counts().head(5).to_dict()
        for col in df.select_dtypes(include="object").columns
    }

    profile["correlation"] = df.corr(numeric_only=True).to_dict()

    return profile