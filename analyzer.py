from pathlib import Path

import pandas as pd

from helper import calculate_total, format_currency

PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "data" / "sales.csv"
OUTPUT_DIR = PROJECT_DIR / "output"


def main() -> None:
    sales = pd.read_csv(DATA_PATH)
    sales["total"] = [
        calculate_total(quantity, price)
        for quantity, price in zip(sales["quantity"], sales["price"], strict=True)
    ]

    OUTPUT_DIR.mkdir(exist_ok=True)
    json_path = OUTPUT_DIR / "sales_data.json"
    csv_path = OUTPUT_DIR / "sales_data.csv"
    excel_path = OUTPUT_DIR / "sales_data.xlsx"

    sales.to_json(json_path, orient="records", indent=2)
    sales.to_csv(csv_path, index=False)
    sales.to_excel(excel_path, index=False)

    print(f"Processed {len(sales)} sales records.")
    print(f"Grand total: {format_currency(sales['total'].sum())}")
    print("Saved:")
    print(f"- {json_path.relative_to(PROJECT_DIR)}")
    print(f"- {csv_path.relative_to(PROJECT_DIR)}")
    print(f"- {excel_path.relative_to(PROJECT_DIR)}")


if __name__ == "__main__":
    main()
