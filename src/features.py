import pandas as pd

def compute_feature(df, entity_id, label_time, feature):
    entity = feature["entity"]
    col = feature["column"]
    agg = feature["agg"]
    window_days = feature["window_days"]

    # Filter entity
    df_entity = df[df[entity] == entity_id]

    # Point-in-time filtering
    df_entity = df_entity[df_entity["end_time"] < label_time]

    start_time = label_time - pd.Timedelta(days=window_days)
    df_entity = df_entity[df_entity["end_time"] >= start_time]

    if df_entity.empty:
        return 0

    if agg == "mean":
        return df_entity[col].mean()
    elif agg == "count":
        return df_entity[col].count()
    elif agg == "sum":
        return df_entity[col].sum()
    elif agg == "max":
        return df_entity[col].max()

    return 0