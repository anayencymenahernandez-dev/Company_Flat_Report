import pandas as pd
import re

FILE_PATH = r"C:\Users\adminis\Desktop\Company Flat Report\Data for File Combining Test v2.xlsx"
OUTPUT_PATH = r"C:\Users\adminis\Desktop\Company Flat Report\Company_Flat_File.csv"

MONTH = "December"

xls = pd.ExcelFile(FILE_PATH)
all_rows = []

for sheet in xls.sheet_names:

    raw_df = pd.read_excel(FILE_PATH, sheet_name=sheet, header=None)

    # --- Set correct header row ---
    raw_df.columns = raw_df.iloc[2]
    df = raw_df.iloc[3:].reset_index(drop=True)

    df = df.loc[:, df.columns.notna()]
    company_name = sheet

    # --- Identify ALL possible Details columns ---
    details_cols = [
        c for c in df.columns
        if str(c).strip().lower() in ["details", "account", "description"]
    ]

    # Fallback: first column
    if not details_cols:
        details_cols = [df.columns[0]]

    # --- Identify View columns (everything else) ---
    view_cols = [c for c in df.columns if c not in details_cols]

    for idx in range(len(df)):

        # ---- FORCE Details to scalar ----
        detail_series = df.loc[idx, details_cols]

        if isinstance(detail_series, pd.Series):
            detail_series = detail_series.dropna()
            if detail_series.empty:
                continue
            detail_value = detail_series.iloc[0]
        else:
            detail_value = detail_series

        if detail_value is None or pd.isna(detail_value):
            continue

        row = {
            "Company Name": company_name,
            "Month": MONTH,
            "Details": str(detail_value).strip()
        }

        year = ""
        version = ""

        for view in view_cols:
            value_series = df.loc[idx, df.columns == view]

            numeric_value = (
                pd.to_numeric(value_series, errors="coerce")
                .sum()
            )

            row[str(view).strip()] = numeric_value

            if not year and isinstance(view, str):
                match = re.match(r"(\d{4})([BFA])", view)
                if match:
                    year = match.group(1)
                    version = match.group(2)

        row["Year"] = year
        row["Version"] = version

        all_rows.append(row)

# --- CREATE FINAL DATAFRAME ---
final_df = pd.DataFrame(all_rows)

# Column order
base_cols = ["Company Name", "Year", "Month", "Version", "Details"]
other_cols = [c for c in final_df.columns if c not in base_cols]
final_df = final_df[base_cols + other_cols]

final_df.to_csv(OUTPUT_PATH, index=False)

print(f"Rows written: {len(final_df)}")
print("Output file created:")
print(OUTPUT_PATH)
