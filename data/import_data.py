# -*- coding:utf-8 -*-
"""
作者：周萱
日期：2026年03月27日
"""
# 把你之前的 create_sample_data() 函数和 df_all 生成代码复制到这里
# ... 省略你已有的代码 ...

# 在最后加上保存到数据库的代码
import sys
sys.path.append('..')  # 添加上级目录到路径
from utils.database import save_data_to_db

# 假设你已经有了 df_all, daily_avg_turnover, stock_avg_turnover
save_data_to_db(df_all, daily_avg_turnover, stock_avg_turnover)
print("数据导入完成！")