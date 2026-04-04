import sqlite3
import pandas as pd
import streamlit as st


@st.cache_data(ttl=3600)
def load_daily_quotes(db_path='data/hs300_data.db'):
    """从数据库加载日线行情数据"""
    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM daily_quotes", conn)
    conn.close()

    # 日期转换
    df['日期'] = pd.to_datetime(df['日期'])

    return df


@st.cache_data(ttl=3600)
def get_stock_list(df):
    """获取股票列表"""
    return df[['股票代码', '股票名称']].drop_duplicates().reset_index(drop=True)