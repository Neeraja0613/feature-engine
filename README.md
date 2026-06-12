# Distributed Feature Engineering Pipeline using Ray

## 📌 Overview

This project implements a **distributed feature engineering pipeline** using Ray.
It simulates a real-world ML feature store system with support for:

* Large-scale data processing
* Configuration-driven feature definitions
* Point-in-time (PIT) correctness
* Parallel computation using Ray

---

## 🛠️ Tech Stack

* Python
* Ray (distributed computing)
* Pandas
* PyArrow (Parquet format)
* YAML (feature registry)
* Pytest (unit testing)

---

## 📁 Project Structure

```
feature-engine/
├── data/raw/                 # Generated dataset (Parquet)
├── output/                   # Final feature matrix + metadata
├── src/
│   ├── generate_data.py      # Data generation script
│   ├── main.py               # Main pipeline (orchestrator)
│   ├── features.py           # Feature computation logic
├── tests/
│   └── test_pit_correctness.py
├── feature_definitions.yml   # Feature registry
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── README.md
```

---

## ⚙️ How to Run

### 1. Install dependencies

```
pip install pandas pyarrow faker pyyaml ray pytest
```

### 2. Generate dataset

```
python src/generate_data.py
```

### 3. Run pipeline

```
python src/main.py
```

### 4. Run tests

```
python -m pytest tests
```

---

## 📊 Features Implemented

* Driver & Rider level features
* Aggregations: mean, count, sum, max
* Time windows: 1 day, 7 days, 30 days
* Config-driven feature definitions using YAML

---

## 🧠 Point-in-Time Correctness

The pipeline ensures **no data leakage** by:

* Using only records where `end_time < label_timestamp`
* Applying time-window filtering before aggregation

Unit test (`test_pit_correctness.py`) validates this behavior.

---

## ⚡ Distributed Processing

* Uses Ray for parallel execution
* Data is partitioned and processed across workers
* Simulates straggler behavior in computation

---

## 📦 Output

After execution, the pipeline generates:

### 1. Feature Matrix

* Location: `output/features.parquet`
* Contains:

  * entity_id
  * label_timestamp
  * computed features
  * entity_date (partition column)

### 2. Metadata File

* Location: `output/metadata.json`
* Contains:

  * computation timestamp
  * feature list
  * source data path

---

## 🐳 Docker Support

Docker setup is included:

* `Dockerfile`
* `docker-compose.yml`

> Note: Docker build may take longer due to large dependencies like Ray and PyArrow.
> The project runs successfully in local Python environment.

---

## ✅ Status

* Pipeline execution: ✔ Successful
* Output generation: ✔ Completed
* Unit test: ✔ Passed

---

## 🚀 Summary

This project demonstrates:

* Scalable feature engineering
* Distributed data processing
* Correct ML feature computation (no leakage)
* Real-world MLOps concepts
