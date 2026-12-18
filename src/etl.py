from pathlib import Path
import random
import sqlite3
import pandas as pd

RAW_PATH = Path("data/raw/orders.csv")
PROCESSED_PATH = Path("data/processed/orders_clean.csv")
DB_PATH = Path("db/orders.db")


def generate_synthetic_orders(csv_path: Path = RAW_PATH, rows: int = 30) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    products = [
        ("Notebook", 120.0),
        ("Pen", 25.0),
        ("Bottle", 350.0),
        ("Backpack", 1500.0),
        ("Headphones", 2200.0),
    ]
    data = []
    for i in range(1, rows + 1):
        product, price = random.choice(products)
        qty = None if i % 6 == 0 else random.randint(1, 5)
        data.append(
            {
                "order_id": i,
                "order_date": f"2026-12-{(i % 28) + 1:02d}",
                "product": product,
                "quantity": qty,
                "unit_price": price,
            }
        )
    pd.DataFrame(data).to_csv(csv_path, index=False)


def transform_orders(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["quantity"] = cleaned["quantity"].fillna(1).astype(int)
    cleaned["unit_price"] = cleaned["unit_price"].astype(float)
    cleaned["revenue"] = cleaned["quantity"] * cleaned["unit_price"]
    return cleaned


def run_etl(
    raw_path: Path = RAW_PATH,
    processed_path: Path = PROCESSED_PATH,
    db_path: Path = DB_PATH,
) -> pd.DataFrame:
    if not raw_path.exists():
        generate_synthetic_orders(raw_path)

    df_raw = pd.read_csv(raw_path)
    df_clean = transform_orders(df_raw)

    processed_path.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(processed_path, index=False)

    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(db_path) as conn:
        df_clean.to_sql("orders_clean", conn, if_exists="replace", index=False)

    total_orders = len(df_clean)
    total_revenue = round(df_clean["revenue"].sum(), 2)
    top_product = (
        df_clean.groupby("product")["revenue"].sum().idxmax()
        if not df_clean.empty
        else "N/A"
    )
    print(f"total_orders: {total_orders}")
    print(f"total_revenue: {total_revenue}")
    print(f"top_product_by_revenue: {top_product}")
    return df_clean


if __name__ == "__main__":
    run_etl()
