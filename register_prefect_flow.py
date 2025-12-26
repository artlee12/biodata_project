#!/usr/bin/env python3
"""
Регистрация и запуск ETL flow через Prefect API
"""
import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, '/workspace')

from prefect import serve
from flows.etl_flow import etl_flow

if __name__ == "__main__":
    # Регистрируем flow для Prefect UI
    print("📋 Регистрация flow в Prefect...")
    print("Flow будет доступен в Prefect UI по адресу: http://localhost:4200")
    print("Для остановки нажмите Ctrl+C")
    print()
    
    # Запускаем serve для регистрации flow
    etl_flow.serve(name="online-retail-etl")

