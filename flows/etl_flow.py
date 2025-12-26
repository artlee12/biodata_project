from prefect import flow, task
from prefect_dask.task_runners import DaskTaskRunner
from dask_jobs.transformations import (
    ensure_tables,
    extract_csv_to_raw,
    transform_metrics,
    load_metrics,
)


@task
def ensure_tables_task():
    ensure_tables()


@task
def extract_task(csv_path: str):
    extract_csv_to_raw(csv_path)


@task
def transform_task(use_dask: bool = False):
    return transform_metrics(use_dask=use_dask)


@task
def load_task(cust, daily):
    load_metrics(cust, daily)


@flow(
    name="online-retail-etl",
    task_runner=DaskTaskRunner(address="tcp://dask-scheduler:8786"),
)
def etl_flow(csv_path: str = "data/online_retail.csv", use_dask: bool = False):
    # 1) гарантируем, что есть таблицы
    ensure_tables_task()
    # 2) загружаем CSV в raw_transactions
    extract_task(csv_path)
    # 3) считаем агрегаты (pandas или Dask)
    cust, daily = transform_task(use_dask)
    # 4) записываем customer_metrics и daily_sales
    load_task(cust, daily)


if __name__ == "__main__":
    etl_flow(use_dask=True)
