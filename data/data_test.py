# -*- coding:utf-8 -*-
"""
作者：周萱
日期：2026年03月29日
"""
import akshare as ak
import sqlite3
import time
import random

stock_info=ak.stock_zh_a_hist(
        symbol='000001',
        period="daily",
        start_date="20250101",
        end_date="20260301",
        adjust="qfq"
    )
print(stock_info.head())
