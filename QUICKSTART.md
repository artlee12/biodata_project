# ⚡ Быстрый старт

## Минимальные шаги для запуска

### 0. Убедитесь, что Docker запущен
```bash
# Проверка Docker
docker info
```
Если видите ошибку, запустите **Docker Desktop** и попробуйте снова.

### 1. Автоматический запуск (рекомендуется)
```bash
./start.sh
```

### 2. Или ручной запуск

#### Проверка проекта
```bash
python3 check_project.py
```

#### Запуск всех сервисов
```bash
# Для новых версий Docker
docker compose up -d

# Или для старых версий (если команда выше не работает)
docker-compose up -d
```

### 3. Ожидание готовности (30-60 секунд)
```bash
docker compose logs -f
```
Нажмите `Ctrl+C` когда увидите, что все сервисы запустились.

### 4. Загрузка данных
```bash
# Для новых версий Docker
docker compose exec prefect python /workspace/flows/etl_flow.py

# Или для старых версий
docker-compose exec prefect python /workspace/flows/etl_flow.py
```

Это займет 2-5 минут. Дождитесь завершения.

### 5. Открыть дашборд
Откройте в браузере: **http://localhost:8501**

---

## 🎯 Доступные сервисы

| Сервис | URL | Описание |
|--------|-----|----------|
| **Streamlit** | http://localhost:8501 | 📊 Интерактивный дашборд |
| **Jupyter Lab** | http://localhost:8932 | 📓 Ноутбуки для анализа |
| **Prefect UI** | http://localhost:4200 | 🔄 Мониторинг ETL |
| **Dask Dashboard** | http://localhost:8787 | ⚡ Мониторинг обработки |

---

## 🛑 Остановка

```bash
# Для новых версий Docker
docker compose down

# Или для старых версий
docker-compose down
```

---

## ❓ Проблемы?

См. подробное руководство: [GUIDE.md](GUIDE.md)

