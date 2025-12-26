#!/usr/bin/env python3
"""
Прямой запуск ETL без Prefect (для случаев, когда Prefect API еще не готов)
"""
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, '/workspace')

from dask_jobs.transformations import (
    ensure_tables,
    extract_csv_to_raw,
    transform_metrics,
    load_metrics,
)

def main():
    print("🚀 Запуск ETL процесса...")
    print("=" * 60)
    
    # 1. Создание таблиц
    print("\n📋 Шаг 1: Создание таблиц в БД...")
    ensure_tables()
    print("✅ Таблицы созданы")
    
    # 2. Загрузка данных из CSV
    print("\n📥 Шаг 2: Загрузка данных из CSV в БД...")
    csv_path = "data/online_retail.csv"
    extract_csv_to_raw(csv_path)
    print("✅ Данные загружены в raw_transactions")
    
    # 3. Трансформация (без Dask для простоты)
    print("\n🔄 Шаг 3: Обработка и расчет метрик...")
    cust, daily = transform_metrics(use_dask=False)
    print(f"✅ Рассчитано метрик для {len(cust)} клиентов и {len(daily)} дней")
    
    # 4. Загрузка витрин
    print("\n💾 Шаг 4: Сохранение витрин данных...")
    load_metrics(cust, daily)
    print("✅ Витрины сохранены")
    
    print("\n" + "=" * 60)
    print("✅ ETL процесс завершен успешно!")
    print("\nТеперь можно открыть дашборд: http://localhost:8501")

if __name__ == "__main__":
    main()

