# 📚 Подробное руководство по запуску и использованию проекта

## 🎯 Что делает этот проект?

Этот проект обрабатывает данные онлайн-ритейла (продажи) и создает аналитические витрины данных:
- Загружает данные из CSV файла в PostgreSQL
- Обрабатывает данные с помощью Dask (распределенная обработка)
- Создает метрики по клиентам и ежедневным продажам
- Визуализирует результаты в интерактивном дашборде

---

## 📋 Предварительные требования

### 1. Установка Docker

**Для macOS:**
```bash
# Скачайте Docker Desktop с официального сайта:
# https://www.docker.com/products/docker-desktop/

# Или установите через Homebrew:
brew install --cask docker
```

**Проверка установки:**
```bash
docker --version
docker compose version
```

### 2. Проверка проекта

Убедитесь, что все файлы на месте:
```bash
cd /Users/artemli/Desktop/bigdata_project
python3 check_project.py
```

Должны увидеть: `✅ Все файлы на месте! Проект готов к запуску.`

---

## 🚀 Пошаговый запуск проекта

### Шаг 1: Запуск всех сервисов

Откройте терминал в директории проекта и выполните:

```bash
cd /Users/artemli/Desktop/bigdata_project
docker compose up -d
```

**Что происходит:**
- Скачиваются Docker образы (первый раз может занять 5-10 минут)
- Запускаются контейнеры:
  - PostgreSQL (база данных)
  - Dask Scheduler и Worker (обработка данных)
  - Prefect (оркестрация)
  - Jupyter Lab (ноутбуки)
  - Streamlit (дашборд)

**Проверка статуса:**
```bash
docker compose ps
```

Все сервисы должны быть в статусе `Up` или `running`.

### Шаг 2: Ожидание готовности сервисов

Подождите 30-60 секунд, пока все сервисы полностью запустятся. Проверить логи:

```bash
# Все логи
docker compose logs

# Логи конкретного сервиса
docker compose logs postgres
docker compose logs streamlit
docker compose logs jupyterlab
```

### Шаг 3: Загрузка данных (ETL процесс)

Данные нужно загрузить в базу данных. Есть два способа:

#### Способ 1: Через Prefect UI (рекомендуется)

1. Откройте в браузере: **http://localhost:4200**
2. В интерфейсе Prefect найдите flow `online-retail-etl`
3. Запустите его через UI

#### Способ 2: Через командную строку

```bash
# Войдите в контейнер Prefect
docker compose exec prefect bash

# Запустите ETL flow
cd /workspace
python flows/etl_flow.py

# Или с использованием Dask (для больших данных)
python -c "from flows.etl_flow import etl_flow; etl_flow(use_dask=True)"
```

**Что происходит:**
1. Создаются таблицы в PostgreSQL
2. Загружаются данные из `data/online_retail.csv` в таблицу `raw_transactions`
3. Вычисляются метрики по клиентам и дням
4. Сохраняются витрины данных: `customer_metrics` и `daily_sales`

**Время выполнения:** 2-5 минут для файла ~46 MB

### Шаг 4: Просмотр дашборда

После загрузки данных откройте в браузере:

**http://localhost:8501**

Вы увидите:
- 📊 Общую выручку
- 👥 Количество уникальных клиентов
- 📅 Количество торговых дней
- 📈 График ежедневной выручки
- 🏆 Топ-10 клиентов по выручке

---

## 🛠 Использование компонентов

### 1. Streamlit Dashboard (http://localhost:8501)

**Что это:** Интерактивный веб-дашборд для визуализации данных

**Как использовать:**
- Откройте в браузере
- Дашборд автоматически обновляется при изменении данных в БД
- Если видите предупреждение "Таблицы данных еще не созданы" - запустите ETL flow (Шаг 3)

**Обновление данных:**
- После повторного запуска ETL flow дашборд покажет обновленные данные
- Обновите страницу в браузере (F5)

### 2. Jupyter Lab (http://localhost:8932)

**Что это:** Интерактивная среда для анализа данных

**Как использовать:**
1. Откройте http://localhost:8932 в браузере
2. Найдите файл `eda_online_retail.ipynb`
3. Откройте его и запускайте ячейки (Shift+Enter)

**Примеры работы:**
```python
# Подключение к БД
from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("postgresql+psycopg2://retail_user:retail_pass@postgres:5432/retail_db")

# Чтение данных
df = pd.read_sql("SELECT * FROM customer_metrics", con=engine)
print(df.head())
```

### 3. Prefect UI (http://localhost:4200)

**Что это:** Интерфейс для мониторинга и управления ETL процессами

**Как использовать:**
- Просматривайте историю запусков flow
- Мониторьте статус задач (успешно/ошибка)
- Запускайте flow вручную
- Просматривайте логи выполнения

**Основные разделы:**
- **Flows** - список всех flow
- **Flow Runs** - история запусков
- **Tasks** - отдельные задачи
- **Deployments** - развернутые flow

### 4. Dask Dashboard (http://localhost:8787)

**Что это:** Мониторинг распределенной обработки данных

**Как использовать:**
- Откройте http://localhost:8787
- Просматривайте:
  - Активные задачи
  - Использование ресурсов
  - Граф выполнения задач
  - Производительность worker'ов

**Когда полезно:**
- При обработке больших данных
- Для оптимизации производительности
- Для отладки медленных операций

### 5. PostgreSQL (localhost:5432)

**Что это:** База данных для хранения данных

**Подключение:**
```bash
# Через командную строку
docker compose exec postgres psql -U retail_user -d retail_db

# Или используйте любой PostgreSQL клиент:
# Host: localhost
# Port: 5432
# User: retail_user
# Password: retail_pass
# Database: retail_db
```

**Основные таблицы:**
- `raw_transactions` - сырые данные из CSV
- `customer_metrics` - метрики по клиентам
- `daily_sales` - ежедневные продажи

**Примеры запросов:**
```sql
-- Количество записей
SELECT COUNT(*) FROM raw_transactions;

-- Топ клиентов
SELECT * FROM customer_metrics ORDER BY total_sum DESC LIMIT 10;

-- Продажи по дням
SELECT * FROM daily_sales ORDER BY sales_date;
```

---

## 🔄 Типичные сценарии использования

### Сценарий 1: Первый запуск проекта

```bash
# 1. Запуск сервисов
docker compose up -d

# 2. Ожидание готовности (30-60 сек)
docker compose logs -f

# 3. Загрузка данных
docker compose exec prefect python /workspace/flows/etl_flow.py

# 4. Открыть дашборд
# http://localhost:8501
```

### Сценарий 2: Перезагрузка данных

```bash
# Очистить старые данные (опционально)
docker compose exec postgres psql -U retail_user -d retail_db -c "TRUNCATE TABLE raw_transactions, customer_metrics, daily_sales;"

# Загрузить данные заново
docker compose exec prefect python /workspace/flows/etl_flow.py
```

### Сценарий 3: Использование Dask для больших данных

```bash
# Запуск ETL с использованием Dask
docker compose exec prefect python -c "
from flows.etl_flow import etl_flow
etl_flow(use_dask=True)
"
```

### Сценарий 4: Работа с Jupyter для анализа

1. Откройте http://localhost:8932
2. Создайте новый ноутбук
3. Импортируйте функции:
```python
from dask_jobs.transformations import *
from sqlalchemy import create_engine
import pandas as pd

# Подключение
engine = create_engine("postgresql+psycopg2://retail_user:retail_pass@postgres:5432/retail_db")

# Ваш анализ...
```

---

## 🐛 Решение проблем

### Проблема: Сервисы не запускаются

```bash
# Проверьте логи
docker compose logs

# Перезапустите сервисы
docker compose down
docker compose up -d
```

### Проблема: "Connection refused" в дашборде

- Убедитесь, что PostgreSQL запущен: `docker compose ps`
- Проверьте, что данные загружены (запустите ETL flow)
- Подождите несколько секунд после запуска сервисов

### Проблема: Данные не загружаются

```bash
# Проверьте, что файл существует
docker compose exec jupyterlab ls -lh /home/jovyan/work/data/

# Проверьте логи ETL
docker compose exec prefect python /workspace/flows/etl_flow.py

# Проверьте таблицы в БД
docker compose exec postgres psql -U retail_user -d retail_db -c "\dt"
```

### Проблема: Порты заняты

Если порты уже используются, измените их в `docker-compose.yml`:
```yaml
ports:
  - "8502:8501"  # Вместо 8501 используйте 8502
```

### Проблема: Недостаточно памяти

```bash
# Остановите ненужные сервисы
docker compose stop dask-worker
docker compose stop jupyterlab

# Или ограничьте ресурсы в docker-compose.yml
```

---

## 📊 Структура данных

### Таблица: raw_transactions
Сырые данные из CSV файла:
- `invoice_no` - номер счета
- `stock_code` - код товара
- `description` - описание
- `quantity` - количество
- `invoice_datetime` - дата и время
- `unit_price` - цена за единицу
- `customer_id` - ID клиента
- `country` - страна

### Таблица: customer_metrics
Метрики по клиентам:
- `customer_id` - ID клиента
- `first_purchase` - первая покупка
- `last_purchase` - последняя покупка
- `n_transactions` - количество транзакций
- `total_sum` - общая сумма покупок
- `avg_check` - средний чек

### Таблица: daily_sales
Ежедневные продажи:
- `sales_date` - дата
- `n_transactions` - количество транзакций
- `total_sum` - общая сумма

---

## 🛑 Остановка проекта

```bash
# Остановить все сервисы
docker compose down

# Остановить и удалить данные (volumes)
docker compose down -v

# Остановить конкретный сервис
docker compose stop streamlit
```

---

## 📝 Полезные команды

```bash
# Просмотр статуса
docker compose ps

# Просмотр логов
docker compose logs -f [service_name]

# Перезапуск сервиса
docker compose restart [service_name]

# Вход в контейнер
docker compose exec [service_name] bash

# Просмотр использования ресурсов
docker stats

# Очистка неиспользуемых образов
docker system prune -a
```

---

## 🎓 Дополнительные ресурсы

- **Streamlit документация**: https://docs.streamlit.io/
- **Prefect документация**: https://docs.prefect.io/
- **Dask документация**: https://docs.dask.org/
- **PostgreSQL документация**: https://www.postgresql.org/docs/

---

## ✅ Чеклист первого запуска

- [ ] Docker установлен и запущен
- [ ] Проект проверен (`python3 check_project.py`)
- [ ] Сервисы запущены (`docker compose up -d`)
- [ ] Все сервисы в статусе "Up" (`docker compose ps`)
- [ ] ETL flow выполнен успешно
- [ ] Дашборд открывается и показывает данные (http://localhost:8501)
- [ ] Jupyter Lab доступен (http://localhost:8932)
- [ ] Prefect UI работает (http://localhost:4200)

---

**Удачи в работе с проектом! 🚀**

