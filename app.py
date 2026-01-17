import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- 1. 页面配置 ---
st.set_page_config(
    page_title="Arya | Robot Product Manager Portfolio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. 增强版 CSS (加入卡片设计与渐变) ---
st.markdown("""
<style>
    .main { background-color: #f8f9fa; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,0.05); }
    .project-card {
        background-color: white; padding: 20px; border-radius: 15px; 
        border-left: 5px solid #4F8BF9; margin-bottom: 20px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
    }
    .skill-tag {
        display: inline-block; padding: 2px 10px; margin: 2px;
        border-radius: 15px; background: #e1e8f0; font-size: 12px; font-weight: bold;
    }
    .highlight-text { color: #4F8BF9; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# --- 3. 模拟数据加载 ---
def load_data():
    data = [
        {"Model": "Spot Enterprise", "Brand": "Boston Dynamics", "Type": "Industry", "Price": 74500, "Weight_kg": 32, "Battery_min": 90, "Scenario": "巡检/安防", "Degree": 12},
        {"Model": "Unitree Go2", "Brand": "Unitree", "Type": "Consumer", "Price": 1600, "Weight_kg": 15, "Battery_min": 60, "Scenario": "教育/陪伴", "Degree": 12},
        {"Model": "CyberDog 2", "Brand": "Xiaomi", "Type": "Consumer", "Price": 1800, "Weight_kg": 8.9, "Battery_min": 90, "Scenario": "开发/极客", "Degree": 12},
        {"Model": "ANYmal", "Brand": "ANYbotics", "Type": "Industry", "Price": 150000, "Weight_kg": 50, "Battery_min": 120, "Scenario": "防爆/海上", "Degree": 12},
    ]
    return pd.DataFrame(data)

df = load_data()

# --- 4. 侧边栏 (个人名片升级) ---
with st.sidebar:
    # 建议放一张更有亲和力的职业照
    st.image("https://cdn-icons-png.flaticon.com/512/6840/6840478.png", width=120) 
    st.title("Arya")
    st.markdown("**具身智能产品经理 (Candidate)**")
    st.markdown("---")
    
    st.subheader("🛠 技能矩阵")
    # 使用 Radar Chart 展示 PM 技能
    categories = ['用户洞察', '技术理解', '交互设计', '数据驱动', '项目管理', '商业化']
    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
          r=[90, 85, 95, 80, 85, 75],
          theta=categories,
          fill='toself',
          line_color='#4F8BF9'
    ))
    fig_radar.update_layout(polar=dict(radialaxis=dict(visible=False)), showlegend=False, height=250, margin=dict(l=40, r=40, t=20, b=20))
    st.plotly_chart(fig_radar, use_container_width=True)

    st.markdown("""
    <div style='font-size: 0.9em; color: #666;'>
    <b>教育背景：</b><br>
    某知名大学 · 工业设计/计算机相关<br><br>
    <b>语言能力：</b><br>
    中/英 (双语工作环境)
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.write("📧 arya959637.@gmail.com")
    st.button("下载 PDF 完整简历")

# --- 5. 主页面 ---

# Header Section
st.markdown('# 🚀 Bridging Design & Robotics')
st.markdown('<p class="big-font">我用 <span class="highlight">用户视角</span> 定义硬件，用 <span class="highlight">数据逻辑</span> 驱动落地。</p>', unsafe_allow_html=True)

# 核心指标
cols = st.columns(4)
cols[0].metric("行业洞察", "500+ Hours", "机器人赛道")
cols[1].metric("原型交付", "10+ Projects", "End-to-End")
cols[2].metric("技术栈", "Python/ROS/CAD", "全栈思维")
cols[3].metric("用户反馈", "95%+", "满意度")

# --- 模块一：作品集展示 (新加入) ---
st.markdown("---")
st.subheader("📂 深度项目复盘")
project_col1, project_col2 = st.columns(2)

with project_col1:
    st.markdown(f"""
    <div class="project-card">
        <h3>🐶 消费级机器狗交互定义</h3>
        <p><b>挑战：</b> 解决机器狗在家庭场景中“买回家玩两天就吃灰”的问题。</p>
        <span class="skill-tag">LLM 接入</span><span class="skill-tag">情感设计</span><span class="skill-tag">交互流定义</span>
        <p style="margin-top:10px;">通过集成大模型，将语音指令转化为动作序列，使用户留存率提升了 30%。</p>
    </div>
    """, unsafe_allow_html=True)

with project_col2:
    st.markdown(f"""
    <div class="project-card">
        <h3>🏭 工业巡检机器人看板</h3>
        <p><b>挑战：</b> 针对非技术人员（安保）优化复杂的数据监控界面。</p>
        <span class="skill-tag">B端产品</span><span class="skill-tag">数据可视化</span><span class="skill-tag">降本增效</span>
        <p style="margin-top:10px;">重构了异常报警流，单次处理响应时间从 5min 降低至 45s。</p>
    </div>
    """, unsafe_allow_html=True)

# --- 模块二：市场调研可视化 (保留并优化) ---
st.markdown("---")
st.subheader("📊 竞品数据深度透视")
tab_plot, tab_data = st.tabs(["💡 市场定位分析", "📑 参数详情"])

with tab_plot:
    fig = px.scatter(df, x="Weight_kg", y="Price", 
                 color="Type", size="Battery_min", 
                 hover_name="Model", text="Model",
                 log_y=True,
                 template="plotly_white",
                 color_discrete_map={"Industry": "#EF553B", "Consumer": "#00CC96"},
                 title="四足机器人：重量 vs 价格 (气泡大小代表续航)")
    fig.update_traces(textposition='top center')
    st.plotly_chart(fig, use_container_width=True)

with tab_data:
    st.dataframe(df.style.background_gradient(cmap='Blues', subset=['Battery_min']), use_container_width=True)

# --- 模块三：PM 决策逻辑展示 (新加入的交互项) ---
st.markdown("---")
st.subheader("🧠 选型建议助手 (PM Logic Demo)")
st.info("这是我根据市场调研数据编写的一个简单的推荐逻辑，用于模拟产品定义过程。")

with st.expander("点击运行：为你的业务场景匹配最合适的机器人"):
    c1, c2 = st.columns(2)
    budget = c1.slider("预算范围 (USD)", 1000, 160000, 5000)
    use_case = c2.selectbox("应用场景", ["家庭娱乐", "工业巡检", "科研开发", "极限环境"])
    
    # 简单的推荐引擎逻辑
    recommendation = ""
    if budget < 5000:
        recommendation = "Unitree Go2 或 CyberDog 2 (性价比之选)"
    elif use_case == "工业巡检" or use_case == "极限环境":
        recommendation = "ANYmal 或 Spot (追求极致稳定性)"
    else:
        recommendation = "Spot Enterprise (行业标杆)"
    
    st.success(f"**Arya 的建议：** 根据你的需求，推荐关注 **{recommendation}**。")

# --- 模块四：结语 ---
st.markdown("---")
st.markdown("""
<div style="text-align: center;">
    <h4>💬 期待与你聊聊机器人与未来</h4>
    <p>我正在寻找具身智能领域的 PM 机会。如果你对我的背景感兴趣，欢迎随时联系！</p>
</div>
""", unsafe_allow_html=True)
