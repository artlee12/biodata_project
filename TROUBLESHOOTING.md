# 🔧 Решение проблем

## Проблема: "unknown shorthand flag: 'd' in -d"

**Причина:** Docker daemon не запущен или используется старая версия Docker.

**Решение:**

1. **Запустите Docker Desktop:**
   - Откройте приложение Docker Desktop
   - Дождитесь, пока иконка Docker в строке меню станет зеленой
   - Проверьте: `docker info` (должно работать без ошибок)

2. **Проверьте версию Docker:**
   ```bash
   docker --version
   ```

3. **Попробуйте альтернативные команды:**
   
   **Если `docker compose` не работает:**
   ```bash
   # Установите docker-compose отдельно
   brew install docker-compose
   
   # Или используйте старый синтаксис
   docker-compose up -d
   ```
   
   **Если `docker-compose` не работает:**
   ```bash
   # Используйте новый синтаксис
   docker compose up -d
   ```

4. **Используйте скрипт запуска:**
   ```bash
   ./start.sh
   ```
   Скрипт автоматически определит правильную команду.

---

## Проблема: "Cannot connect to the Docker daemon"

**Причина:** Docker daemon не запущен.

**Решение:**
1. Запустите Docker Desktop
2. Дождитесь полной загрузки (иконка в строке меню)
3. Проверьте: `docker ps` (должно работать)

---

## Проблема: "Port already in use"

**Причина:** Порт уже занят другим приложением.

**Решение:**

1. **Найдите процесс, использующий порт:**
   ```bash
   # Для порта 8501 (Streamlit)
   lsof -i :8501
   
   # Для порта 5432 (PostgreSQL)
   lsof -i :5432
   ```

2. **Остановите процесс или измените порт в docker-compose.yml:**
   ```yaml
   services:
     streamlit:
       ports:
         - "8502:8501"  # Используйте другой порт
   ```

---

## Проблема: "Connection refused" в дашборде

**Причина:** Сервисы еще не запустились или данные не загружены.

**Решение:**

1. **Проверьте статус сервисов:**
   ```bash
   docker compose ps
   # или
   docker-compose ps
   ```

2. **Проверьте логи:**
   ```bash
   docker compose logs streamlit
   docker compose logs postgres
   ```

3. **Убедитесь, что данные загружены:**
   ```bash
   docker compose exec prefect python /workspace/flows/etl_flow.py
   ```

4. **Подождите 30-60 секунд после запуска сервисов**

---

## Проблема: "No such file or directory: data/online_retail.csv"

**Причина:** Файл данных не найден или путь неправильный.

**Решение:**

1. **Проверьте наличие файла:**
   ```bash
   ls -lh data/online_retail.csv
   ```

2. **Если файла нет, убедитесь, что он в правильной директории:**
   ```bash
   # Должен быть в data/online_retail.csv
   ```

---

## Проблема: "ModuleNotFoundError" или ошибки импорта

**Причина:** Зависимости не установлены в контейнере.

**Решение:**

1. **Пересоздайте контейнеры:**
   ```bash
   docker compose down
   docker compose up -d --build
   ```

2. **Или установите зависимости вручную:**
   ```bash
   docker compose exec streamlit pip install -r requirements.txt
   ```

---

## Проблема: Медленная работа или нехватка памяти

**Причина:** Недостаточно ресурсов системы.

**Решение:**

1. **Остановите ненужные сервисы:**
   ```bash
   docker compose stop jupyterlab
   docker compose stop dask-worker
   ```

2. **Увеличьте память Docker Desktop:**
   - Откройте Docker Desktop → Settings → Resources
   - Увеличьте Memory до 4-8 GB

3. **Ограничьте ресурсы в docker-compose.yml:**
   ```yaml
   services:
     postgres:
       deploy:
         resources:
           limits:
             memory: 2G
   ```

---

## Проблема: Данные не обновляются в дашборде

**Причина:** Кэш Streamlit или старые данные в БД.

**Решение:**

1. **Очистите кэш Streamlit:**
   - Обновите страницу с Ctrl+Shift+R (hard refresh)
   - Или перезапустите контейнер:
     ```bash
     docker compose restart streamlit
     ```

2. **Перезагрузите данные:**
   ```bash
   docker compose exec postgres psql -U retail_user -d retail_db -c "TRUNCATE TABLE raw_transactions, customer_metrics, daily_sales;"
   docker compose exec prefect python /workspace/flows/etl_flow.py
   ```

---

## Проблема: Ошибки при загрузке данных (ETL)

**Причина:** Проблемы с подключением к БД или данными.

**Решение:**

1. **Проверьте подключение к БД:**
   ```bash
   docker compose exec postgres psql -U retail_user -d retail_db -c "SELECT 1;"
   ```

2. **Проверьте логи ETL:**
   ```bash
   docker compose exec prefect python /workspace/flows/etl_flow.py
   ```

3. **Проверьте формат CSV файла:**
   ```bash
   head -5 data/online_retail.csv
   ```

---

## Полезные команды для диагностики

```bash
# Проверка статуса всех контейнеров
docker compose ps

# Просмотр логов всех сервисов
docker compose logs

# Просмотр логов конкретного сервиса
docker compose logs [service_name]

# Вход в контейнер
docker compose exec [service_name] bash

# Перезапуск сервиса
docker compose restart [service_name]

# Полная перезагрузка (удаление и создание заново)
docker compose down
docker compose up -d

# Очистка всех данных (осторожно!)
docker compose down -v
```

---

## Если ничего не помогает

1. **Полная перезагрузка:**
   ```bash
   docker compose down -v
   docker system prune -a
   docker compose up -d
   ```

2. **Проверьте системные требования:**
   - macOS 10.15+ или Linux
   - Минимум 8 GB RAM
   - 20 GB свободного места на диске

3. **Обратитесь к логам:**
   ```bash
   docker compose logs > logs.txt
   # Отправьте файл logs.txt для анализа
   ```

