import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import os

fake = Faker()

NUM_ROWS = 5000000

def generate_data():
    data = []

    start_date = datetime(2023, 1, 1)

    for i in range(NUM_ROWS):
        start_time = start_date + timedelta(minutes=np.random.randint(0, 525600))
        end_time = start_time + timedelta(minutes=np.random.randint(5, 60))

        data.append([
            i,
            np.random.randint(1, 1000),
            np.random.randint(1, 1000),
            start_time,
            end_time,
            round(np.random.uniform(1, 20), 2),
            round(np.random.uniform(5, 50), 2),
            np.random.randint(1, 10)
        ])

    df = pd.DataFrame(data, columns=[
        "trip_id", "driver_id", "rider_id",
        "start_time", "end_time",
        "distance_km", "fare_usd", "city_id"
    ])

    os.makedirs("data/raw", exist_ok=True)
    df.to_parquet("data/raw/trips.parquet", index=False)

if __name__ == "__main__":
    generate_data()