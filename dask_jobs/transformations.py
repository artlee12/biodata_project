# dask_jobs/transformations.py

import pandas as pd
import dask.dataframe as dd
from sqlalchemy import create_engine, text


# === Подключение к БД ===

DATABASE_URL = (
    "postgresql+psycopg2://retail_user:retail_pass@postgres:5432/retail_db"
)


def get_engine():
    """Создаёт SQLAlchemy engine для подключения к PostgreSQL."""
    return create_engine(DATABASE_URL)


# === CREATE TABLES ===

def ensure_tables():
    """Создаёт таблицы raw_transactions, customer_metrics, daily_sales, если их ещё нет."""
    create_raw = """
    CREATE TABLE IF NOT EXISTS raw_transactions (
        invoice_no        VARCHAR,
        stock_code        VARCHAR,
        description       TEXT,
        quantity          INTEGER,
        invoice_datetime  TIMESTAMP,
        unit_price        NUMERIC,
        customer_id       INTEGER,
        country           VARCHAR
    );
    """

    create_customer_metrics = """
    CREATE TABLE IF NOT EXISTS customer_metrics (
        customer_id      INTEGER,
        first_purchase   TIMESTAMP,
        last_purchase    TIMESTAMP,
        n_transactions   INTEGER,
        total_sum        NUMERIC,
        avg_check        NUMERIC
    );
    """

    create_daily_sales = """
    CREATE TABLE IF NOT EXISTS daily_sales (
        sales_date       DATE,
        n_transactions   INTEGER,
        total_sum        NUMERIC
    );
    """

    engine = get_engine()
    with engine.connect() as conn:
        conn.execute(text(create_raw))
        conn.execute(text(create_customer_metrics))
        conn.execute(text(create_daily_sales))
        conn.commit()


# === EXTRACT: CSV → raw_transactions ===

def extract_csv_to_raw(csv_path: str = "data/online_retail.csv"):
    """
    Читает CSV с продажами и загружает строки в таблицу raw_transactions.
    Таблица должна быть создана заранее (ensure_tables).
    """
    engine = get_engine()

    df = pd.read_csv(csv_path, encoding="latin1")
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    df_load = df.rename(
        columns={
            "InvoiceNo": "invoice_no",
            "StockCode": "stock_code",
            "Description": "description",
            "Quantity": "quantity",
            "InvoiceDate": "invoice_datetime",
            "UnitPrice": "unit_price",
            "CustomerID": "customer_id",
            "Country": "country",
        }
    )

    df_load.to_sql(
        "raw_transactions",
        con=engine,
        if_exists="append",   # дописываем в сырую таблицу
        index=False,
        chunksize=10000,
        method="multi",
    )


# === TRANSFORM: расчёт метрик в pandas/Dask ===

def transform_metrics(use_dask: bool = False):
    """
    Берёт данные из raw_transactions, фильтрует по правилам
    и считает два датафрейма: customer_metrics и daily_sales.

    Если use_dask=True, группировки считаются в Dask,
    но на выходе возвращаются pandas.DataFrame.
    """
    engine = get_engine()

    query = """
    SELECT invoice_no, stock_code, description, quantity,
           invoice_datetime, unit_price, customer_id, country
    FROM raw_transactions
    """
    df_raw = pd.read_sql(query, con=engine)

    # Фильтрация
    mask_valid = (
        ~df_raw["invoice_no"].astype(str).str.startswith("C")
        & (df_raw["quantity"] > 0)
        & df_raw["customer_id"].notna()
    )
    df_valid = df_raw[mask_valid].copy()
    df_valid["line_amount"] = df_valid["quantity"] * df_valid["unit_price"]

    # ====== Вариант на pandas (по умолчанию) ======
    if not use_dask:
        cust = (
            df_valid.groupby("customer_id")
            .agg(
                first_purchase=("invoice_datetime", "min"),
                last_purchase=("invoice_datetime", "max"),
                n_transactions=("invoice_no", "nunique"),
                total_sum=("line_amount", "sum"),
            )
            .reset_index()
        )
        cust["avg_check"] = cust["total_sum"] / cust["n_transactions"]

        df_valid["date"] = df_valid["invoice_datetime"].dt.date
        daily = (
            df_valid.groupby("date")
            .agg(
                n_transactions=("invoice_no", "nunique"),
                total_sum=("line_amount", "sum"),
            )
            .reset_index()
            .rename(columns={"date": "sales_date"})
        )
        return cust, daily

    # ====== Вариант на Dask ======
    ddf = dd.from_pandas(df_valid, npartitions=8)

    # --- агрегаты по клиентам ---
    first_purchase_dd = (
        ddf.groupby("customer_id")["invoice_datetime"]
        .min()
        .rename("first_purchase")
    )
    last_purchase_dd = (
        ddf.groupby("customer_id")["invoice_datetime"]
        .max()
        .rename("last_purchase")
    )
    n_transactions_dd = (
        ddf.groupby("customer_id")["invoice_no"]
        .nunique()
        .rename("n_transactions")
    )
    total_sum_dd = (
        ddf.groupby("customer_id")["line_amount"]
        .sum()
        .rename("total_sum")
    )

    # считаем в pandas и склеиваем
    first_purchase = first_purchase_dd.compute()
    last_purchase = last_purchase_dd.compute()
    n_transactions = n_transactions_dd.compute()
    total_sum = total_sum_dd.compute()

    cust = (
        pd.concat(
            [first_purchase, last_purchase, n_transactions, total_sum],
            axis=1,
        )
        .reset_index()
    )
    cust["avg_check"] = cust["total_sum"] / cust["n_transactions"]

    # --- агрегаты по дням ---
    ddf = ddf.assign(date=ddf["invoice_datetime"].dt.date)

    daily_n_tr_dd = (
        ddf.groupby("date")["invoice_no"]
        .nunique()
        .rename("n_transactions")
    )
    daily_sum_dd = (
        ddf.groupby("date")["line_amount"]
        .sum()
        .rename("total_sum")
    )

    daily_n_tr = daily_n_tr_dd.compute()
    daily_sum = daily_sum_dd.compute()

    daily = (
        pd.concat([daily_n_tr, daily_sum], axis=1)
        .reset_index()
        .rename(columns={"date": "sales_date"})
    )

    return cust, daily


# === LOAD: запись витрин ===

def load_metrics(cust: pd.DataFrame, daily: pd.DataFrame):
    """Записывает датафреймы cust и daily в таблицы customer_metrics и daily_sales."""
    engine = get_engine()

    cust.to_sql(
        "customer_metrics",
        con=engine,
        if_exists="replace",
        index=False,
    )

    daily.to_sql(
        "daily_sales",
        con=engine,
        if_exists="replace",
        index=False,
    )
