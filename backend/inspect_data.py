import pandas as pd
import sys

try:
    df = pd.read_excel('ai_wellness_data.xlsx')
    print(f'Shape: {df.shape}')
    print(f'\nColumns: {list(df.columns)}')
    print(f'\nFirst few rows:')
    print(df.head(10))
    print(f'\nData types:')
    print(df.dtypes)
    print(f'\nUnique conditions:')
    print(df["Condition"].unique() if "Condition" in df.columns else "No Condition column")
    print(f'\nUnique severities:')
    print(df["Severity"].unique() if "Severity" in df.columns else "No Severity column")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
