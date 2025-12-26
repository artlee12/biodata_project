#!/bin/bash

# Скрипт для запуска проекта с проверками

echo "🔍 Проверка Docker..."

# Проверка установки Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker не установлен!"
    echo "Установите Docker Desktop: https://www.docker.com/products/docker-desktop/"
    exit 1
fi

# Проверка запуска Docker daemon
if ! docker info &> /dev/null; then
    echo "❌ Docker daemon не запущен!"
    echo "Запустите Docker Desktop и попробуйте снова."
    exit 1
fi

echo "✅ Docker установлен и запущен"

# Определение команды compose
if docker compose version &> /dev/null; then
    COMPOSE_CMD="docker compose"
    echo "✅ Используется: docker compose"
elif command -v docker-compose &> /dev/null; then
    COMPOSE_CMD="docker-compose"
    echo "✅ Используется: docker-compose"
else
    echo "❌ Docker Compose не найден!"
    echo "Установите Docker Compose или обновите Docker Desktop"
    exit 1
fi

# Проверка проекта
echo ""
echo "🔍 Проверка структуры проекта..."
python3 check_project.py
if [ $? -ne 0 ]; then
    echo "❌ Проверка проекта не пройдена!"
    exit 1
fi

# Запуск сервисов
echo ""
echo "🚀 Запуск сервисов..."
$COMPOSE_CMD up -d

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Сервисы запущены!"
    echo ""
    echo "⏳ Подождите 30-60 секунд, пока все сервисы запустятся..."
    echo ""
    echo "📊 Доступные сервисы:"
    echo "   - Streamlit: http://localhost:8501"
    echo "   - Jupyter Lab: http://localhost:8932"
    echo "   - Prefect UI: http://localhost:4200"
    echo "   - Dask Dashboard: http://localhost:8787"
    echo ""
    echo "📝 Следующий шаг: загрузите данные"
    echo "   $COMPOSE_CMD exec prefect python /workspace/flows/etl_flow.py"
else
    echo "❌ Ошибка при запуске сервисов!"
    exit 1
fi

