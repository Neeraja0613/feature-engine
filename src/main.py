import pandas as pd
import numpy as np
import yaml
import os
from datetime import datetime
from multiprocessing import Pool
from features import compute_feature


# ----------------------------
# WORKER FUNCTION (FIXED)
# ----------------------------
def process_partition(args):
    partition, df, feature_defs = args

    results = []

    entity_ids = partition["entity_id"].unique()

    # Filter only needed rows
    df_local = df[df["driver_id"].isin(entity_ids)]

    for _, row in partition.iterrows():
        entity_id = row["entity_id"]
        label_time = row["label_time"]

        feature_values = {}

        for f in feature_defs:
            val = compute_feature(df_local, entity_id, label_time, f)
            feature_values[f["name"]] = val

        results.append({
            "entity_id": entity_id,
            "label_timestamp": label_time,
            **feature_values
        })

    return pd.DataFrame(results)


# ----------------------------
# MAIN
# ----------------------------
if __name__ == "__main__":

    print("Loading data...")
    df = pd.read_parquet("data/raw/trips.parquet")

    print("Optimizing memory...")
    df["driver_id"] = df["driver_id"].astype("int32")
    df["rider_id"] = df["rider_id"].astype("int32")
    df["city_id"] = df["city_id"].astype("int16")
    df["fare_usd"] = df["fare_usd"].astype("float32")
    df["distance_km"] = df["distance_km"].astype("float32")

    print("Loading features...")
    with open("feature_definitions.yml") as f:
        feature_defs = yaml.safe_load(f)["features"]

    print("Creating labels...")
    labels = df.sample(2000)[["driver_id", "end_time"]]
    labels.columns = ["entity_id", "label_time"]

    print("Partitioning...")
    unique_ids = labels["entity_id"].unique()
    chunks = np.array_split(unique_ids, 2)

    partitions = []
    for chunk in chunks:
        part = labels[labels["entity_id"].isin(chunk)]
        partitions.append(part)

    print("Processing...")

    # 👇 KEY FIX: pass df + features to workers
    args = [(p, df, feature_defs) for p in partitions]

    pool = Pool(2)
    results = pool.map(process_partition, args)

    print("Combining results...")
    final_df = pd.concat(results)

    final_df["entity_date"] = final_df["label_timestamp"].dt.date

    print("Saving output...")
    os.makedirs("output", exist_ok=True)
    final_df.to_parquet("output/features.parquet", index=False)

    import json
    metadata = {
        "computation_timestamp": str(datetime.utcnow()),
        "features": [{"name": f["name"], "version": 1.0} for f in feature_defs],
        "source_data_path": "data/raw/"
    }

    with open("output/metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print("✅ Pipeline completed successfully")