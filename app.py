import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.database import load_daily_quotes, get_stock_list
from utils.indicators import calculate_amihud, calculate_moving_average, classify_market_cap, assign_industry

# 页面配置
st.set_page_config(page_title="A股流动性分析系统", page_icon="📊", layout="wide")

st.title("📈 A股市场流动性可视化分析系统")
st.markdown("---")


# 加载数据（带缓存）
@st.cache_data
def load_and_process():
    df = load_daily_quotes()
    df = calculate_amihud(df)
    df = calculate_moving_average(df)
    df = classify_market_cap(df)
    df['行业'] = df['股票名称'].apply(assign_industry)
    return df


df = load_and_process()

# 侧边栏
with st.sidebar:
    st.header("⚙️ 筛选设置")

    stock_list = get_stock_list(df)
    selected_stocks = st.multiselect(
        "选择股票",
        options=stock_list['股票名称'].tolist(),
        default=['贵州茅台', '宁德时代'][:1]
    )

    date_range = st.date_input(
        "选择时间范围",
        value=[pd.to_datetime('2025-01-01'), pd.to_datetime('2026-03-01')]
    )

# 四个标签页
tab1, tab2, tab3, tab4 = st.tabs(["📊 市场整体", "📉 大小盘对比", "🔥 行业分布", "🔍 个股分析"])

# ==================== Tab1: 市场整体 ====================
with tab1:
    st.header("全市场流动性走势")

    daily_avg = df.groupby('日期')['换手率'].mean().reset_index()

    fig = px.line(daily_avg, x='日期', y='换手率',
                  title='2025-2026年A股日均换手率走势',
                  labels={'换手率': '换手率 (%)', '日期': '日期'})
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("平均换手率", f"{daily_avg['换手率'].mean():.2f}%")
    with col2:
        st.metric("最高换手率", f"{daily_avg['换手率'].max():.2f}%")
    with col3:
        st.metric("最低换手率", f"{daily_avg['换手率'].min():.2f}%")

# ==================== Tab2: 大小盘对比 ====================
with tab2:
    st.header("大小盘股票流动性对比")

    daily_group = df.groupby(['日期', '市值分组'])['换手率'].mean().reset_index()

    fig = px.line(daily_group, x='日期', y='换手率', color='市值分组',
                  title='大盘股 vs 小盘股 换手率对比',
                  labels={'换手率': '换手率 (%)', '日期': '日期'})
    fig.update_layout(height=500)
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df.groupby('市值分组')['换手率'].agg(['mean', 'std']).round(4))

# ==================== Tab3: 行业分布 ====================
with tab3:
    st.header("行业月度换手率热力图")

    df['月份'] = df['日期'].dt.to_period('M').astype(str)
    industry_monthly = df.groupby(['行业', '月份'])['换手率'].mean().reset_index()

    import plotly.express as px

    fig = px.imshow(
        industry_monthly.pivot(index='行业', columns='月份', values='换手率'),
        text_auto='.1f',
        color_continuous_scale='YlOrRd',
        title='各行业月度换手率'
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

# ==================== Tab4: 个股分析 ====================
with tab4:
    st.header("个股流动性分析")

    if selected_stocks:
        stock_df = df[df['股票名称'].isin(selected_stocks)]

        fig = go.Figure()
        for stock in selected_stocks:
            stock_data = stock_df[stock_df['股票名称'] == stock]
            fig.add_trace(go.Scatter(
                x=stock_data['日期'], y=stock_data['换手率'],
                mode='lines', name=stock
            ))
        fig.update_layout(title='个股换手率对比', height=500)
        st.plotly_chart(fig, use_container_width=True)

        # 显示选中的股票数据表
        st.dataframe(stock_df[['日期', '股票名称', '换手率', 'Amihud', '换手率_MA20']].head(20))