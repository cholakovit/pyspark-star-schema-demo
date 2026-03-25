# Spark data modeling demo (star schema)

Minimal **PySpark** pipeline: read **orders** and **products** from CSV, **cast and join**, then write **`fact_sales`** and **`dim_product`** as **Parquet** under `data/mart/`. Uses **local-cluster** mode (two executors) to mimic a small cluster.

## GitHub

| Field | Suggestion |
|-------|------------|
| **Repository name** | `pyspark-star-schema-demo` or `spark-data-modeling-demo` |
| **Description** | Minimal PySpark ETL: orders + products CSV → join → fact_sales & dim_product Parquet. Local-cluster Spark. |

**Short description (≤350 chars):**  
`PySpark demo: ingest CSV orders/products, transform (casts + join), load star-style fact_sales and dim_product Parquet. Spark local-cluster[2,2,1024]. Python 3.13+, PySpark 4.x.`

## What it does

1. **Ingest** — `data/raw/orders.csv`, `products.csv` → DataFrames.
2. **Transform** — Type casts; **left join** on `product_id`.
3. **Model** — `fact_sales` (measures + keys, `revenue = quantity × price`) and `dim_product` (distinct product attributes).

The ASCII diagram below shows a **full** star (date, customer, store). **This repo only builds `fact_sales` and `dim_product`**—the rest are illustrative.

## Local cluster mode

`local-cluster[2, 2, 1024]` → two worker JVMs, 2 cores and 1024 MB RAM each (plus driver memory in code).

## Star schema (concept)

| Piece | Role |
|-------|------|
| **Fact** | Measures (amounts, counts) and foreign keys to dimensions. |
| **Dimensions** | Descriptive attributes for filters and group-bys. |

```
         dim_product
              *
              |
    dim_date  *  dim_customer    ← not implemented in this demo
              |
              *  fact_sales (center)
              |
    dim_store *                    ← not implemented in this demo
```

## Project layout

```
spark-data-modeling-demo/
├── main.py                 # entrypoint → src.main
├── pyproject.toml
├── uv.lock
├── data/
│   ├── raw/                # orders.csv, products.csv
│   └── mart/               # Parquet output (created on run)
└── src/
    ├── __init__.py
    ├── main.py             # Spark session + pipeline orchestration
    ├── ingest.py
    ├── transform.py
    └── model.py
```

## Run

Requires **Java** for Spark. From the repository root:

```bash
uv sync
uv run python main.py
```

Or:

```bash
uv run python -m src.main
```

## License

Add a `LICENSE` file when publishing the repository.
