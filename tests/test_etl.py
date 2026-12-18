import pandas as pd
from src.etl import transform_orders


def test_revenue_column_exists_and_non_negative() -> None:
    sample = pd.DataFrame(
        [
            {"order_id": 1, "order_date": "2026-12-01", "product": "Pen", "quantity": 2, "unit_price": 25.0},
            {"order_id": 2, "order_date": "2026-12-02", "product": "Notebook", "quantity": 3, "unit_price": 100.0},
        ]
    )
    result = transform_orders(sample)
    assert "revenue" in result.columns
    assert (result["revenue"] >= 0).all()


def test_missing_quantity_filled_with_one() -> None:
    sample = pd.DataFrame(
        [
            {"order_id": 1, "order_date": "2026-12-01", "product": "Bottle", "quantity": None, "unit_price": 350.0},
        ]
    )
    result = transform_orders(sample)
    assert result.loc[0, "quantity"] == 1
    assert result.loc[0, "revenue"] == 350.0
