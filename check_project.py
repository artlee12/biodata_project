#!/usr/bin/env python3
"""
Скрипт для проверки структуры проекта и наличия всех необходимых файлов.
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """Проверяет существование файла."""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description}: {filepath} - НЕ НАЙДЕН")
        return False

def check_directory_exists(dirpath, description):
    """Проверяет существование директории."""
    if os.path.isdir(dirpath):
        print(f"✅ {description}: {dirpath}")
        return True
    else:
        print(f"❌ {description}: {dirpath} - НЕ НАЙДЕН")
        return False

def main():
    """Основная функция проверки."""
    print("=" * 60)
    print("Проверка структуры проекта bigdata_project")
    print("=" * 60)
    
    base_path = Path(__file__).parent
    errors = []
    
    # Проверка основных файлов
    print("\n📄 Основные файлы:")
    files_to_check = [
        ("requirements.txt", "Файл зависимостей"),
        ("docker-compose.yml", "Docker Compose конфигурация"),
        ("README.md", "Документация проекта"),
        ("eda_online_retail.ipynb", "Jupyter ноутбук"),
    ]
    
    for filepath, desc in files_to_check:
        if not check_file_exists(base_path / filepath, desc):
            errors.append(filepath)
    
    # Проверка директорий
    print("\n📁 Директории:")
    dirs_to_check = [
        ("dashboards", "Директория дашбордов"),
        ("dask_jobs", "Директория Dask задач"),
        ("data", "Директория данных"),
        ("flows", "Директория ETL потоков"),
    ]
    
    for dirpath, desc in dirs_to_check:
        if not check_directory_exists(base_path / dirpath, desc):
            errors.append(dirpath)
    
    # Проверка файлов в директориях
    print("\n📄 Файлы в директориях:")
    files_in_dirs = [
        ("dashboards/app.py", "Streamlit приложение"),
        ("dask_jobs/transformations.py", "Dask трансформации"),
        ("flows/etl_flow.py", "Prefect ETL flow"),
        ("data/online_retail.csv", "Исходные данные"),
    ]
    
    for filepath, desc in files_in_dirs:
        if not check_file_exists(base_path / filepath, desc):
            errors.append(filepath)
    
    # Проверка размера данных
    csv_path = base_path / "data" / "online_retail.csv"
    if csv_path.exists():
        size_mb = csv_path.stat().st_size / (1024 * 1024)
        print(f"\n📊 Размер файла данных: {size_mb:.2f} MB")
    
    # Итог
    print("\n" + "=" * 60)
    if errors:
        print(f"❌ Найдено {len(errors)} проблем:")
        for error in errors:
            print(f"   - {error}")
        sys.exit(1)
    else:
        print("✅ Все файлы на месте! Проект готов к запуску.")
        print("\nДля запуска используйте:")
        print("  docker compose up")
        sys.exit(0)

if __name__ == "__main__":
    main()

