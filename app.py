import streamlit as st
import pandas as pd
import plotly.express as px

# robot-portfolio
# --- 1. 页面配置 (设计感的体现) ---
st.set_page_config(
    page_title="Robot PM Portfolio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义一些简单的 CSS 让页面更好看
st.markdown("""
<style>
    .big-font { font-size:24px !important; font-weight: bold; }
    .highlight { color: #4F8BF9; font-weight: bold; }
    .stMetric { background-color: #f0f2f6; padding: 10px; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# --- 2. 数据层 (模拟数据库) ---
# PM 核心技能：用 Pandas 处理结构化数据，而不是简单的 JSON
def load_data():
    data = [
        {"Model": "Spot Enterprise", "Brand": "Boston Dynamics", "Type": "Industry", "Price": 74500, "Weight_kg": 32, "Battery_min": 90, "Scenario": "巡检/安防"},
        {"Model": "Unitree Go2", "Brand": "Unitree", "Type": "Consumer", "Price": 1600, "Weight_kg": 15, "Battery_min": 60, "Scenario": "教育/陪伴"},
        {"Model": "CyberDog 2", "Brand": "Xiaomi", "Type": "Consumer", "Price": 1800, "Weight_kg": 8.9, "Battery_min": 90, "Scenario": "开发/极客"},
        {"Model": "ANYmal", "Brand": "ANYbotics", "Type": "Industry", "Price": 150000, "Weight_kg": 50, "Battery_min": 120, "Scenario": "防爆/海上"},
    ]
    return pd.DataFrame(data)

df = load_data()

# --- 3. 侧边栏 (个人简介) ---
with st.sidebar:
    st.image("avatar2.jpg", width=150) 
    st.title("Hi, I'm Arya")
    st.write("设计 x 技术 | 具身智能 PM 候选人")
    st.info("用同理心定义交互，用工程思维落地产品。")
    st.info("这是我使用 **Python (Streamlit + Pandas)** 开发的行业调研 Demo，用于展示我的快速开发与数据分析能力。")

    st.markdown("### 联系方式")
    st.text("📧 arya959637.@gmail.com")
    st.text("🔗 github.com/arya959637")

# --- 4. 主页面内容 ---

# 头部 Hero Section
st.title("🚀 具身智能：从设计思维到数据驱动")
st.markdown("针对 **四足机器人 (Quadruped Robots)** 市场的竞品分析与产品定位思考。")
st.markdown("---")

# 模块 A: 关键指标概览 (Dashboard 感觉)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("调研产品数", f"{len(df)} 款", "涵盖中美头部厂商")
with col2:
    avg_price_c = df[df['Type']=='Consumer']['Price'].mean()
    st.metric("消费级均价", f"${avg_price_c:,.0f}", "市场下沉趋势明显")
with col3:
    st.metric("核心痛点", "场景定义", "硬件过剩，软件不足")

# 模块 B: 交互式图表 (展示 Python 数据可视化能力)
st.subheader("📊 市场格局分析 (Price vs Weight)")
st.caption("通过散点图分析产品定位：左下角为轻量消费级，右上角为重型工业级。")

# 使用 Plotly 画交互图
fig = px.scatter(df, x="Weight_kg", y="Price", 
                 color="Type", 
                 size="Battery_min", 
                 hover_name="Model",
                 text="Model",
                 log_y=True, # 价格跨度大，使用对数坐标
                 title="四足机器人：重量与价格分布图 (气泡大小=续航时间)")
st.plotly_chart(fig, use_container_width=True)

# 模块 C: 详细数据对比 (Pandas 的强项)
st.subheader("📋 详细参数对比表")
filter_type = st.radio("筛选赛道:", ["All", "Consumer", "Industry"], horizontal=True)

if filter_type == "All":
    display_df = df
else:
    display_df = df[df['Type'] == filter_type]

# 展示表格，并高亮最大/最小值
st.dataframe(
    display_df.style.highlight_max(axis=0, color='#ffcccc', subset=['Price', 'Weight_kg', 'Battery_min'])
              .highlight_min(axis=0, color='#ccffcc', subset=['Price', 'Weight_kg', 'Battery_min']),
    use_container_width=True
)
st.caption("注：红色背景表示该列数值最高，绿色表示最低。")

# 模块 D: 产品定位思考 (PM Insight)
st.markdown("---")
st.subheader("💡 我的产品思考")

tab1, tab2 = st.tabs(["用户体验 (UX)", "技术演进 (Tech)"])

with tab1:
    st.markdown("""
    **作为设计转型的 PM，我认为当前的痛点在于：**
    1. **交互冷冰冰**：目前的机器狗更像遥控玩具，缺乏基于 LLM 的情感交互。
    2. **非标场景**：在家庭环境中，除了“看家”，缺乏类似“取快递”、“倒垃圾”的实际闭环能力。
    
    **我的定位建议：**
    不做“全能狗”，做特定场景的**“功能型外设”**（如：专为老人设计的跌倒检测与辅助狗）。
    """)

with tab2:
    st.markdown("""
    **技术关注点：**
    *   **Sim2Real**：如何利用强化学习在仿真环境快速迭代。
    *   **端到端控制**：从传统的 MPC (模型预测控制) 转向纯学习算法。
    *   **多模态感知**：视觉 + 触觉 + 听觉的融合。
    """)