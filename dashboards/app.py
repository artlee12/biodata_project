# dashboards/app.py
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text
import time

st.set_page_config(page_title="Online Retail Analytics", layout="wide")

DATABASE_URL = "postgresql+psycopg2://retail_user:retail_pass@postgres:5432/retail_db"

@st.cache_resource
def get_engine():
    """Создаёт и кэширует подключение к БД."""
    return create_engine(DATABASE_URL)

st.title("Online Retail Analytics Dashboard")

try:
    engine = get_engine()
    
    # Проверяем подключение и наличие таблиц
    with engine.connect() as conn:
        # Проверяем существование таблиц
        result = conn.execute(text("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_name IN ('customer_metrics', 'daily_sales')
        """))
        tables = [row[0] for row in result]
        
        if 'customer_metrics' not in tables or 'daily_sales' not in tables:
            st.warning("⚠️ Таблицы данных еще не созданы. Запустите ETL flow для загрузки данных.")
            st.info("Используйте Prefect flow: `python flows/etl_flow.py`")
            st.stop()
    
    # Читаем витрины
    cust = pd.read_sql("SELECT * FROM customer_metrics ORDER BY total_sum DESC", con=engine)
    daily = pd.read_sql("SELECT * FROM daily_sales ORDER BY sales_date", con=engine)
    
    if cust.empty or daily.empty:
        st.warning("⚠️ Таблицы пусты. Запустите ETL flow для загрузки данных.")
        st.stop()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Revenue", f"${cust['total_sum'].sum():,.0f}")
    with col2:
        st.metric("Unique Customers", len(cust))
    with col3:
        st.metric("Trading Days", len(daily))
    
    st.subheader("Daily Revenue Trend")
    st.line_chart(daily.set_index("sales_date")["total_sum"])
    
    st.subheader("Top 10 Customers by Revenue")
    st.bar_chart(cust.head(10).set_index("customer_id")["total_sum"])
    
except Exception as e:
    st.error(f"❌ Ошибка подключения к базе данных: {str(e)}")
    st.info("Убедитесь, что PostgreSQL запущен и доступен по адресу postgres:5432")
