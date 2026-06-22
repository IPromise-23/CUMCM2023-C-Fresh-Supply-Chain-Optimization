"""Small reusable data-processing helpers for the legacy Excel workflow."""

from __future__ import annotations

import pandas as pd


def daily_sales(
    data: pd.DataFrame,
    *,
    date_column: str = "销售日期",
    sales_column: str = "销量(千克)",
    start: str = "2020-07-01",
    end: str = "2023-06-30",
) -> pd.DataFrame:
    """Aggregate daily sales over a continuous date range."""

    frame = data.copy()
    frame[date_column] = pd.to_datetime(frame[date_column])
    dates = pd.date_range(start=start, end=end, freq="D")
    grouped = frame.groupby(date_column)[sales_column].sum()

    return pd.DataFrame(
        {
            date_column: dates,
            "销售量(千克)": [float(grouped.get(date, 0.0)) for date in dates],
        }
    )


def monthly_sales_by_item(
    data: pd.DataFrame,
    *,
    date_column: str = "销售日期",
    item_column: str = "单品编码",
    sales_column: str = "销量(千克)",
    start: str = "2020-07-01",
    end: str = "2023-06-30",
) -> pd.DataFrame:
    """Aggregate monthly sales by item code."""

    frame = data.copy()
    frame[date_column] = pd.to_datetime(frame[date_column])
    filtered = frame[(frame[date_column] >= start) & (frame[date_column] <= end)].copy()
    filtered["销售月份"] = filtered[date_column].dt.strftime("%Y-%m")

    return (
        filtered.groupby([item_column, "销售月份"], as_index=False)[sales_column]
        .sum()
        .rename(columns={sales_column: "总销量"})
    )


def split_by_weekday(
    data: pd.DataFrame,
    *,
    date_column: str = "销售日期",
) -> dict[str, pd.DataFrame]:
    """Split rows into weekday-specific data frames."""

    frame = data.copy()
    frame[date_column] = pd.to_datetime(frame[date_column])
    frame["weekday"] = frame[date_column].dt.day_name()
    return {weekday: group.drop(columns=["weekday"]) for weekday, group in frame.groupby("weekday")}

