import pandas as pd
from src.features import compute_feature

def test_pit():
    data = [
        [101, "2023-10-26 10:00:00", 10],
        [101, "2023-10-26 12:00:00", 20]
    ]

    df = pd.DataFrame(data, columns=["driver_id", "end_time", "fare_usd"])
    df["end_time"] = pd.to_datetime(df["end_time"])

    feature = {
        "entity": "driver_id",
        "column": "fare_usd",
        "agg": "mean",
        "window_days": 1
    }

    label_time = pd.Timestamp("2023-10-26 11:00:00")

    val = compute_feature(df, 101, label_time, feature)

    assert val == 10