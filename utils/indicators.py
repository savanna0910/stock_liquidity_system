import pandas as pd
import numpy as np


def calculate_amihud(df):
    """计算Amihud非流动性指标"""
    df = df.copy()
    df['成交额_万元'] = df['成交额'] / 10000
    df['收益率'] = df.groupby('股票代码')['收盘'].pct_change() * 100
    df['Amihud'] = abs(df['收益率']) / (df['成交额_万元'] + 0.001)
    # 处理第一行NaN
    df['Amihud'] = df.groupby('股票代码')['Amihud'].fillna(method='bfill')
    return df


def calculate_moving_average(df, window=20):
    """计算移动平均换手率"""
    df = df.copy()
    df = df.sort_values(['股票代码', '日期'])
    df['换手率_MA20'] = df.groupby('股票代码')['换手率'].transform(
        lambda x: x.rolling(window=window, min_periods=1).mean()
    )
    return df


def classify_market_cap(df):
    """按平均股价分大小盘"""
    df = df.copy()
    stock_avg_price = df.groupby('股票代码')['收盘'].mean().reset_index()
    stock_avg_price.columns = ['股票代码', '平均股价']
    median_price = stock_avg_price['平均股价'].median()

    df = df.merge(stock_avg_price, on='股票代码', how='left')
    df['市值分组'] = df['平均股价'].apply(
        lambda x: '大盘股' if x >= median_price else '小盘股'
    )
    return df


def assign_industry(stock_name):
    """行业分类"""
    industry_map = {
        '茅台': '食品饮料', '洋河': '食品饮料', '金龙鱼': '食品饮料',
        '银行': '金融', '广发': '金融', '南京银行': '金融',
        '农业银行': '金融', '上海银行': '金融',
        '宁德': '新能源', '比亚迪': '新能源', '天齐': '新能源',
        '医药': '医药', '华东医药': '医药', '爱美客': '医药', '智飞': '医药',
        '科技': '科技', '科大': '科技', '金山': '科技', '澜起': '科技',
        '万科': '地产', '招商蛇口': '地产',
    }
    for key, industry in industry_map.items():
        if key in stock_name:
            return industry
    return '其他'