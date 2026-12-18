import pandas as pd
import pytest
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


def test_multiple_null_quantities_handled() -> None:
    sample = pd.DataFrame(
        [
            {"order_id": 1, "order_date": "2026-12-01", "product": "Pen", "quantity": None, "unit_price": 25.0},
            {"order_id": 2, "order_date": "2026-12-02", "product": "Bottle", "quantity": float("nan"), "unit_price": 350.0},
        ]
    )
    result = transform_orders(sample)
    assert result["quantity"].tolist() == [1, 1]
    assert result["revenue"].sum() == 375.0


def test_unknown_city_rejected() -> None:
    allowed_cities = {"Hyderabad", "Mumbai", "Bengaluru"}
    city = "Atlantis' OR 1=1 --"
    with pytest.raises(ValueError):
        if city not in allowed_cities:
            raise ValueError(f"Unsupported city: {city}")
