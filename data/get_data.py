# -*- coding:utf-8 -*-
"""
作者：周萱
日期：2026年03月27日
"""
#流动性: 流动性是指在不引起价格大幅变化的前提下快速完成交易的能力
#A股中代表 沪深300
#换手率 非流动性类指标（Amihud比率、ILLIQ2、Gamma） 成交额
import akshare as ak
import sqlite3
import time
import random


conn = sqlite3.connect('hs300_data.db')

hs300 = ak.index_stock_cons("000300")
codes=hs300['品种代码'].tolist()
names = hs300['品种名称'].tolist()

for code in codes:
    stock_info=ak.stock_zh_a_hist(
        symbol=code,
        period="daily",
        start_date="20250101",
        end_date="20260301",
        adjust="qfq"
    )

    stock_info.to_sql('daily_quotes', conn, if_exists='append', index=False)
    time.sleep(random.uniform(1, 10))
    print(f"{code} 存入成功，共 {len(stock_info)} 条")


conn.close()
print("完成！")






