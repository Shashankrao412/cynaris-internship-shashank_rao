from pathlib import Path
import sqlite3

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "raw" / "retail_sales.csv"
OUTPUT_DIR = ROOT / "data" / "processed"
REPORT_DIR = ROOT / "reports"
DATABASE_PATH = OUTPUT_DIR / "retail_sales.db"
EXCEL_PATH = REPORT_DIR / "sales_summary.xlsx"
REQUIRED_COLUMNS = {
    "transaction_id",
    "order_date",
    "product",
    "category",
    "region",
    "quantity",
    "unit_price",
}


def clean_sales(data: pd.DataFrame) -> pd.DataFrame:
    """Normalize sales records, remove invalid rows and calculate revenue."""
    data = data.copy()
    data.columns = (
        data.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    missing_columns = REQUIRED_COLUMNS - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing_columns))}")

    text_columns = ["transaction_id", "product", "category", "region"]
    for column in text_columns:
        data[column] = data[column].astype("string").str.strip().replace("", pd.NA)

    data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
    data["quantity"] = pd.to_numeric(data["quantity"], errors="coerce")
    data["unit_price"] = pd.to_numeric(data["unit_price"], errors="coerce")

    valid_rows = (
        data["transaction_id"].notna()
        & data["product"].notna()
        & data["category"].notna()
        & data["order_date"].notna()
        & data["quantity"].notna()
        & data["quantity"].gt(0)
        & data["unit_price"].notna()
        & data["unit_price"].ge(0)
    )
    data = data.loc[valid_rows].drop_duplicates(
        subset=["transaction_id"], keep="first"
    )
    data["category"] = data["category"].str.title()
    data["region"] = data["region"].fillna("Unknown").str.title()
    data["product"] = data["product"].str.strip()
    data["revenue"] = (data["quantity"] * data["unit_price"]).round(2)

    return data.sort_values(["order_date", "transaction_id"]).reset_index(drop=True)


def write_outputs(sales: pd.DataFrame) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    sales.to_csv(OUTPUT_DIR / "cleaned_sales.csv", index=False, date_format="%Y-%m-%d")
    with sqlite3.connect(DATABASE_PATH) as connection:
        sales.to_sql("sales", connection, if_exists="replace", index=False)

    monthly = (
        sales.assign(month=sales["order_date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)
        .agg(revenue=("revenue", "sum"), units_sold=("quantity", "sum"))
    )
    by_category = (
        sales.groupby("category", as_index=False)
        .agg(revenue=("revenue", "sum"), units_sold=("quantity", "sum"))
        .sort_values("revenue", ascending=False)
    )
    by_region = (
        sales.groupby("region", as_index=False)
        .agg(
            revenue=("revenue", "sum"),
            transactions=("transaction_id", "nunique"),
        )
        .sort_values("revenue", ascending=False)
    )

    with pd.ExcelWriter(EXCEL_PATH, engine="openpyxl") as writer:
        monthly.to_excel(writer, sheet_name="monthly_sales", index=False)
        by_category.to_excel(writer, sheet_name="sales_by_category", index=False)
        by_region.to_excel(writer, sheet_name="sales_by_region", index=False)
        sales.to_excel(writer, sheet_name="cleaned_data", index=False)


def main() -> None:
    sales = clean_sales(pd.read_csv(DEFAULT_INPUT))
    write_outputs(sales)
    print(f"Clean transactions: {len(sales)}")
    print(f"Total revenue: ${sales['revenue'].sum():,.2f}")
    print(f"SQLite database: {DATABASE_PATH}")
    print(f"Excel report: {EXCEL_PATH}")


if __name__ == "__main__":
    main()
