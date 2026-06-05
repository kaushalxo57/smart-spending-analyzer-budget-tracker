import pandas as pd

def create_dataframe(expenses):
    return pd.DataFrame(
        expenses,
        columns=[
            "ID",
            "Date",
            "Category",
            "Amount",
            "Description"
        ]
    )