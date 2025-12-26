# Big Data Project

Проект для анализа данных онлайн-ритейла с использованием Dask, Prefect и Streamlit.

> 📖 **Для подробных инструкций по запуску см. [GUIDE.md](GUIDE.md)**

## Структура проекта

```
bigdata_project/
├── dashboards/          # Streamlit дашборды
│   └── app.py           # Основной дашборд аналитики
├── dask_jobs/           # Задачи для распределенной обработки данных
│   └── transformations.py
├── data/                # Данные проекта
│   └── online_retail.csv
├── flows/               # ETL потоки (Prefect)
│   └── etl_flow.py
├── docker-compose.yml   # Конфигурация Docker сервисов
├── requirements.txt     # Зависимости Python
└── eda_online_retail.ipynb  # Jupyter ноутбук для EDA
```

## Компоненты

- **PostgreSQL** - база данных для хранения сырых данных и витрин
- **Dask** - распределенная обработка данных
- **Prefect** - оркестрация ETL процессов
- **Streamlit** - интерактивные дашборды
- **Jupyter Lab** - исследовательский анализ данных

## Проверка проекта

Перед запуском проверьте структуру проекта:

```bash
python3 check_project.py
```

## Установка и запуск

### Вариант 1: Docker Compose (рекомендуется)

```bash
# Запуск всех сервисов
docker compose up -d

# Просмотр логов
docker compose logs -f

# Остановка
docker compose down
```

После запуска будут доступны:
- **Streamlit Dashboard**: http://localhost:8501
- **Jupyter Lab**: http://localhost:8932
- **Prefect UI**: http://localhost:4200
- **Dask Dashboard**: http://localhost:8787
- **PostgreSQL**: localhost:5432

### Вариант 2: Локальная установка

```bash
# Установка зависимостей
pip install -r requirements.txt

# Настройка PostgreSQL (требуется отдельная установка)
# Создайте БД: retail_db, пользователь: retail_user, пароль: retail_pass

# Запуск ETL flow
python flows/etl_flow.py

# Запуск Streamlit дашборда
streamlit run dashboards/app.py
```

## Использование

1. **Загрузка данных**: Запустите ETL flow для загрузки данных из CSV в БД
   ```bash
   python flows/etl_flow.py
   ```

2. **Просмотр дашборда**: Откройте Streamlit дашборд в браузере

3. **Работа с данными**: Используйте Jupyter Lab для исследовательского анализа

## Порты

- 5432 - PostgreSQL
- 8501 - Streamlit
- 8932 - Jupyter Lab
- 4200 - Prefect UI
- 8786/8787 - Dask Scheduler/Worker

## 📚 Документация

- **[QUICKSTART.md](QUICKSTART.md)** - ⚡ Быстрый старт (5 минут)
- **[GUIDE.md](GUIDE.md)** - 📖 Подробное руководство по запуску и использованию
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - 🏗 Архитектура и схема работы проекта
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - 🔧 Решение проблем
- **[DEFENSE_PLAN.md](DEFENSE_PLAN.md)** - 📋 План сдачи проектной работы
- **[QUICK_DEFENSE.md](QUICK_DEFENSE.md)** - ⚡ Шпаргалка для защиты проекта

## 🚀 Быстрый запуск

```bash
# 1. Убедитесь, что Docker Desktop запущен
docker info

# 2. Запустите проект
./start.sh

# Или вручную:
docker compose up -d  # или docker-compose up -d для старых версий
```

