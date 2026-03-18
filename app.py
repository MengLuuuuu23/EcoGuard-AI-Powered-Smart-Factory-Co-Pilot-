# 1. Imports (External libraries and core system modules)
import streamlit as st          # Web app framework
import pandas as pd            # Data manipulation
import plotly.express as px    # Data visualization

from PIL import Image          # Image processing (logo handling)
import numpy as np             # Numerical operations

from system import run_system  # Main backend execution

# Business logic / calculations
from core.calculations import (
    calculate_maintenance_cost,
    calculate_replacement_roi,
    calculate_production_recovery,
    get_next_off_peak_time
)

# 2. Logo Processing (Removes black background, Converts to transparent, Enhances brightness for better UI visibility)
def get_clean_logo():
    try:
        img = Image.open("logo.png").convert("RGBA")
        data = np.array(img)
        r, g, b, a = data.T
        black = (r < 40) & (g < 40) & (b < 40) # Identify near-black pixels
        data[..., :-1][black.T] = (0, 0, 0)
        data[..., -1][black.T] = 0
        
        # Increase brightness for visible pixels
        bright_mask = a > 0
        data[..., :-1][bright_mask.T] = np.clip(
            data[..., :-1][bright_mask.T] * 1.8, 0, 255
        ).astype(np.uint8)
        
        return Image.fromarray(data)
    except:
        return None

logo = get_clean_logo()

# 3. Page Configuration
st.set_page_config(
    page_title="EcoGuard AI",
    page_icon=logo if logo else "🌱",
    layout="wide"
)

# 4. Custom UI Styling (Cyberpunk Theme)
st.markdown("""
<style>
:root {
    --bg-primary: #0A0A12;
    --bg-card: #141424;
    --border-base: #2D2D44;
    --border-card: #3A3A5C;
    
    --text-white: #F0F0FF;
    --text-gray: #8A8AB3;
    
    --neon-blue: #00F0FF;    
    --neon-purple: #D000FF; 
    --neon-green: #00FF80;   
    --neon-orange: #FF8000;  
    --neon-yellow: #FFFF00; 
    --neon-teal: #00FFD0;   
    --neon-cyan: #00C0FF;   

    --font-main: "Courier New", monospace;
    --shadow-base: 0 0 20px rgba(0,0,0,0.5);
    --shadow-hover: 0 0 15px rgba(0,240,255,0.2);
    --radius-base: 8px;
    --radius-card: 6px;
    --radius-sm: 4px;
}

.block-container {
    padding-top: 3rem !important; 
    padding-left: 3rem !important;
    padding-right: 3rem !important;
}

h1 {
    font-family: var(--font-main) !important;
    font-size: 2.5rem !important; 
    font-weight: 800 !important;
    text-shadow: 0 0 12px rgba(0,240,255,0.4) !important;
    margin-top: 0 !important; 
    margin-bottom: 0.3rem !important;
}

h2 {
    font-family: var(--font-main) !important;
    font-size: 1.4rem !important; 
    font-weight: 600 !important;
    color: var(--neon-purple) !important;
    text-shadow: 0 0 8px rgba(208,0,255,0.3) !important;
    margin-top: 0 !important; 
    margin-bottom: 0 !important;
}
            
/* Global base styles */
.stApp :not([data-testid="stHeader"]) :not([data-testid="stToolbar"]),
.stApp :not([data-testid="stSidebar"]),
.stApp .block-title,
.stApp .data-row,
.stApp .metric-card,
.stApp .stDataFrame,
.stApp .stSelectbox,
.stApp .stMetric {
    font-family: var(--font-main) !important;
}

.stApp {
    background-color: var(--bg-primary) !important;
    color: var(--text-white) !important;
    padding: 1rem !important;
}

/* Colour block containers  */
.color-block {
    padding: 25px;
    border-radius: var(--radius-base);
    margin-bottom: 25px;
    width: 100%;
    border: 1px solid var(--border-base);
    background: var(--bg-primary);
    box-shadow: var(--shadow-base);
    position: relative;
    overflow: hidden;
}

/* Neon borders + top highlight bar */
.color-block::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px; 
    background: linear-gradient(90deg, transparent, var(--neon-color), transparent);
    animation: glow 3s infinite alternate; 
}
@keyframes glow {
    0% { opacity: 0.6; }
    100% { opacity: 1; }
}
.color-block.blue { border-left: 4px solid var(--neon-blue); --neon-color: var(--neon-blue); }
.color-block.purple { border-left: 4px solid var(--neon-purple); --neon-color: var(--neon-purple); }
.color-block.green { border-left: 4px solid var(--neon-green); --neon-color: var(--neon-green); }
.color-block.orange { border-left: 4px solid var(--neon-orange); --neon-color: var(--neon-orange); }
.color-block.yellow { border-left: 4px solid var(--neon-yellow); --neon-color: var(--neon-yellow); }
.color-block.teal { border-left: 4px solid var(--neon-teal); --neon-color: var(--neon-teal); }
.color-block.cyan { border-left: 4px solid var(--neon-cyan); --neon-color: var(--neon-cyan); }

/* Heading styles */
.block-title {
    font-size: 28px;
    font-weight: 800;
    margin-bottom: 20px;
    color: var(--neon-color) !important;
    text-shadow: 0 0 10px rgba(0,240,255,0.3); 
}

/* Card components */
.metric-card {
    background: var(--bg-card);
    padding: 15px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border-card);
    transition: all 0.2s ease;
}
.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: var(--shadow-hover);
    border-color: var(--neon-color); 
}
.metric-label {
    font-size: 14px;
    color: var(--text-gray);
    margin-bottom: 5px;
}
.metric-value {
    font-size: 26px;
    font-weight: 700;
    color: var(--neon-blue);
    text-shadow: 0 0 8px rgba(0,240,255,0.2);
}

/* Data row style */
.data-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 15px;
    background: var(--bg-card);
    border-radius: var(--radius-card);
    border: 1px solid var(--border-card);
    margin: 8px 0;
    transition: all 0.2s ease;
}
.data-row:hover {
    border-color: var(--neon-color); 
}
.data-label {
    color: var(--text-gray);
    font-size: 16px;
    font-weight: 500;
}
.data-value {
    color: var(--neon-color) !important;
    font-weight: bold;
    font-size: 18px;
    text-shadow: 0 0 8px rgba(0,240,255,0.2);
}

/* Table styles */
.stDataFrame {
    background-color: var(--bg-primary) !important;
    color: var(--text-white) !important;
    border: 1px solid var(--border-base) !important;
}
.stDataFrame th {
    background: var(--bg-card) !important;
    border-bottom: 1px solid var(--border-card) !important;
    color: var(--neon-color) !important;
    text-shadow: 0 0 8px rgba(0,240,255,0.2);
}

/* Drop-down menu style */
.stSelectbox label {
    color: var(--text-white) !important;
}
.stSelectbox div[data-baseweb="select"] {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--neon-orange) !important;
    color: var(--text-white) !important;
    border-radius: var(--radius-card) !important;
    transition: all 0.2s ease;
}
.stSelectbox div[data-baseweb="select"]:hover {
    border-color: var(--neon-purple); 
}
.stSelectbox svg {
    color: var(--neon-orange) !important;
}

/* Metric Component */
.stMetric {
    text-align: center !important;
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border-card) !important;
    border-radius: var(--radius-card) !important;
    padding: 20px !important;
    transition: all 0.2s ease;
}
.stMetric:hover {
    border-color: var(--neon-color); 
}
.stMetric label {
    text-align: center !important;
    width: 100% !important;
    display: block !important;
    color: var(--neon-orange) !important;
    font-size: 18px !important;
    margin-bottom: 15px !important;
    text-shadow: 0 0 8px rgba(255,128,0,0.2);
}
.stMetric [data-testid="stMetricValue"] {
    text-align: center !important;
    width: 100% !important;
    display: block !important;
    color: var(--text-white) !important;
    opacity: 1 !important;
    font-size: 32px !important;
    font-weight: bold !important;
    filter: none !important;
    text-shadow: 0 0 10px rgba(255,255,255,0.1);
}
.stMetric [data-testid="stMetricDelta"] {
    color: var(--neon-purple) !important;
    text-align: center !important;
    text-shadow: 0 0 8px rgba(208,0,255,0.3);
}

</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_results():
    return run_system()

results = load_results()
df = pd.DataFrame(results)

# Header with Logo and Title
if logo:
    col1, col2 = st.columns([1, 4])
    with col1:
        # Vertically centred logo container
        st.markdown('<div style="display: flex; align-items: center; height: 100%; padding-top: 70px;">', unsafe_allow_html=True)
        st.image(logo, width=180)
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
       
        st.markdown('<div>', unsafe_allow_html=True)
        st.title("EcoGuard: AI-Powered Smart Factory Co-Pilot")
        st.markdown('''
        <div style="margin-left: 10px; line-height: 1.3; font-size: 20px; font-weight: normal; color: #fFFFFF;">   
            <div>· Predictive Maintenance</div>    
            <div>· Energy Optimization</div>
            <div>· ESG Intelligence</div>
        </div>
        ''', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
else:
    st.title("EcoGuard: AI-Powered Smart Factory Co-Pilot")
    st.subheader("Predictive Maintenance · Energy Optimization · ESG Intelligence")

st.markdown("<hr style='border:1px solid #333;'>", unsafe_allow_html=True)
st.markdown("<hr style='border: 1px solid #333;'>", unsafe_allow_html=True)

# 7. Factory Overview
machine_count = len(df)                                # Total machines
avg_health = round(df["health_score"].mean(), 1)       # Average health score
total_energy = round(df["energy_waste"].sum(), 2)      # Total energy waste
total_saving = round(df["estimated_cost_saving"].sum(), 2)  # Total cost savings

factory_overview_html = f"""
<div class="color-block blue">
    <div class="block-title">🏭 FACTORY OVERVIEW</div>
    <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px;">
        <div class="metric-card">
            <div class="metric-label">MACHINES MONITORED</div>
            <div class="metric-value">{machine_count}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">AVG HEALTH SCORE</div>
            <div class="metric-value">{avg_health}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">TOTAL ENERGY WASTE (kWh)</div>
            <div class="metric-value">{total_energy}</div>
        </div>
        <div class="metric-card">
            <div class="metric-label">TOTAL COST SAVING (RM)</div>
            <div class="metric-value">{total_saving}</div>
        </div>
    </div>
</div>
"""
st.markdown(factory_overview_html, unsafe_allow_html=True)

# 8. Machine Health Status Table
st.markdown("""
<div class="color-block purple">
    <div class="block-title">🛠 MACHINE HEALTH STATUS</div>
""", unsafe_allow_html=True)

display_df = df[["machine_id", "health_score", "risk", "energy_waste", "current_carbon", "optimized_carbon", "carbon_reduction", "estimated_cost_saving"]]

def highlight_high(s):
    return [
        'background-color: #9A094A; color: white; font-weight: bold' if v == "High"
        else 'background-color: #FF8000; color: white; font-weight: bold' if v == "Medium"
        else ""
        for v in s
    ]

styled_df = display_df.style.apply(highlight_high, subset=['risk']).set_table_styles(
    [{'selector': 'td', 'props': [('background-color', '#1e1e1e'), ('color', 'white'), ('font-family', 'Courier New')]}]
)

st.dataframe(styled_df, use_container_width=True, height=350)
st.markdown("</div>", unsafe_allow_html=True)

# 9. Factory Analytics
st.markdown("""
<div class="color-block green">
    <div class="block-title">📊 FACTORY ANALYTICS</div>
""", unsafe_allow_html=True)

colA, colB = st.columns(2)
with colA:
    fig1 = px.bar(
        df, x="machine_id", y="health_score", color="risk",
        title="MACHINE HEALTH SCORE",
        template="plotly_dark",
        color_discrete_map={"High": "#9A094A", "Medium": "#A54302", "Low": "#018C01"}
    )
    st.plotly_chart(fig1, use_container_width=True)
    
with colB:
    fig2 = px.bar(
        df, x="machine_id", y="energy_waste", color="energy_level",
        title="ENERGY WASTE (kWh)",
        template="plotly_dark",
        color_discrete_map={"High": "#9A049A", "Medium": "#A54302", "Low": "#018C01"}
    )
    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.bar(
        df, x="machine_id", y="carbon_reduction",
        title="POTENTIAL CARBON REDUCTION (kg CO2)",
        template="plotly_dark",
        color_discrete_sequence=["#01A7A7"]
    )
   
st.plotly_chart(fig3, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# 10. AI Maintenance Decision
st.markdown("""
<div class="color-block orange">
    <div class="block-title">🤖 AI MAINTENANCE DECISION</div>
""", unsafe_allow_html=True)

machine_ids = df["machine_id"].tolist()
selected_machine = st.selectbox("SELECT MACHINE", machine_ids, label_visibility="visible")
machine_data = next(r for r in results if r["machine_id"] == selected_machine)
agent = machine_data["agent_decision"]
tariff_period = agent.get("current_tariff_period", "Not Applicable")
tariff_rate = agent.get("current_rate", None)
if tariff_rate is None or tariff_period in ["Not Required", "Not Applicable"]:
    tariff_display = tariff_period
else:
    tariff_display = f"{tariff_period} ({tariff_rate})"

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("HEALTH SCORE", machine_data["health_score"])
with col2:
    risk_value = machine_data["risk"]
    if risk_value == "High":
        st.metric("FAILURE RISK", risk_value, delta="⚠ HIGH RISK")
    else:
        st.metric("FAILURE RISK", risk_value)
with col3:
    st.metric("ENERGY WASTE (kWh)", round(machine_data["energy_waste"],2))

st.markdown("</div>", unsafe_allow_html=True)

# 11. AI Recommendation
st.markdown("""
<div class="color-block purple">
    <div class="block-title">🧠 AI RECOMMENDATION</div>
""", unsafe_allow_html=True)

ai_recommendation_html = f"""
<div class="data-row">
    <span class="data-label">REASON:</span>
    <span class="data-value">{agent.get("reason","Not Applicable")}</span>
</div>

<div class="data-row">
    <span class="data-label">CAUSE:</span>
    <span class="data-value">{agent.get("cause","Not Applicable")}</span>
</div>

<div class="data-row">
    <span class="data-label">SOLUTION:</span>
    <span class="data-value">{agent.get("solution","Not Applicable")}</span>
</div>
<div class="data-row">
    <span class="data-label">MAINTENANCE DECISION:</span>
    <span class="data-value">{agent.get("decision","Not Applicable")}</span>
</div>
<div class="data-row">
    <span class="data-label">TARIFF STRATEGY:</span>
    <span class="data-value">{agent.get("tariff_advice","Not Applicable")}</span>
</div>
<div class="data-row">
    <span class="data-label">TARIFF PERIOD:</span>
    <span class="data-value">{tariff_display}</span>
</div>
"""
st.markdown(ai_recommendation_html, unsafe_allow_html=True)

# Failure Probability
failure_prob = round(machine_data["failure_probability"]*100,2)
failure_html = f"""
<div class="data-row">
    <span class="data-label">FAILURE PROBABILITY:</span>
    <span class="data-value">{failure_prob} %</span>
</div>
"""
st.markdown(failure_html, unsafe_allow_html=True)

recommended_time = agent.get("suggested_time", "Not Applicable")

if "22:00-08:00" in recommended_time:
    recommended_time = get_next_off_peak_time()

time_html = f"""
<div class="data-row">
    <span class="data-label">RECOMMENDED MAINTENANCE TIME:</span>
    <span class="data-value">{recommended_time}</span>
</div>
"""
st.markdown(time_html, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# 12. Asset ROI Analysis
st.markdown("""
<div class="color-block yellow">
    <div class="block-title">💰 ASSET ROI ANALYSIS</div>
""", unsafe_allow_html=True)

if machine_data["risk"] == "Low":
    roi_result = {
        "maintenance_cost": 0,
        "old_machine_total_cost": 0,
        "new_machine_monthly_payment": 0,
        "roi_decision": "Not Applicable",
        "roi_reason": "Machine condition healthy"
    }
else:
    roi_result = {
        "maintenance_cost": agent.get("maintenance_cost", 0),  
        "old_machine_total_cost": agent.get("old_machine_cost", 0),   
        "new_machine_monthly_payment": agent.get("new_machine_payment", 0),  
        "roi_decision": agent.get("roi_decision", "Not Applicable"),  
        "roi_reason": agent.get("roi_reason", "Not Applicable") 
    }

roi_html = f"""
<div class="data-row">
    <span class="data-label">ESTIMATED MAINTENANCE COST (RM):</span>
    <span class="data-value">{roi_result['maintenance_cost']:.2f}</span>
</div>
<div class="data-row">
    <span class="data-label">OLD MACHINE MONTHLY COST (RM):</span>
    <span class="data-value">{roi_result['old_machine_total_cost']:.2f}</span>
</div>
<div class="data-row">
    <span class="data-label">NEW MACHINE MONTHLY PAYMENT (RM):</span>
    <span class="data-value">{roi_result['new_machine_monthly_payment']:.2f}</span>
</div>
<div class="data-row">
    <span class="data-label">ROI DECISION:</span>
    <span class="data-value">{roi_result["roi_decision"]}</span>
</div>
<div class="data-row">
    <span class="data-label">ROI REASON:</span>
    <span class="data-value">{roi_result["roi_reason"]}</span>
</div>
"""
st.markdown(roi_html, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# 13. AI Production Recovery Optimizer
st.markdown("""
<div class="color-block teal">
    <div class="block-title">🏭 AI PRODUCTION RECOVERY OPTIMIZER</div>
""", unsafe_allow_html=True)

# Use current tariff period from AI agent
current_period = agent.get("current_tariff_period", "Off-Peak") 
if machine_data["risk"] == "Low":
    recovery = {
        "production_loss_avoided": 0,
        "electricity_saving": 0,
        "carbon_saving": 0
    }
else:
    recovery = calculate_production_recovery(
        machine_data["energy_waste"],
        current_period,
        machine_data["risk"]
    )

if recovery["electricity_saving"] is None:
    recovery["electricity_saving"] = 0

recovery_html = f"""
<div class="data-row">
    <span class="data-label">PRODUCTION LOSS AVOIDED (RM):</span>
    <span class="data-value">{recovery['production_loss_avoided']:,.2f}</span>
</div>
<div class="data-row">
    <span class="data-label">ELECTRICITY SAVING (RM):</span>
    <span class="data-value">{recovery['electricity_saving']:,.2f}</span>
</div>
<div class="data-row">
    <span class="data-label">CARBON SAVING (kg CO2):</span>
    <span class="data-value">{recovery['carbon_saving']:,.2f}</span>
</div>
"""
st.markdown(recovery_html, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# 14. Maintenance Priority Schedule
st.markdown("""
<div class="color-block cyan">
    <div class="block-title">🛠 MAINTENANCE PRIORITY SCHEDULE</div>
""", unsafe_allow_html=True)

from system import prioritize_machines, filter_actionable_machines


machines = []


for r in results:
    machines.append({
        "machine_id": r["machine_id"],
        "failure_prob": r["failure_probability"],
        "health_score": r["health_score"],   # ✅ IMPORTANT
        "risk": r["risk"],
    })

# Filter machines that require action
machines = filter_actionable_machines(machines)

# Get current tariff period
from core.calculations import get_current_tariff_period
current_period, _ = get_current_tariff_period()

# Generate prioritized schedule
priority_result = prioritize_machines(machines, current_period)

# Display
display_data = []

if current_period == "Off-Peak":

    for i, m in enumerate(priority_result, start=1):
        display_data.append({
            "Priority": i,
            "Machine ID": m["machine_id"],
            "Risk": m["risk"],
            "Health Score": m["health_score"]
        })

else:

    # HIGH → immediate
    for m in priority_result["high_priority"]:
        display_data.append({
            "Priority": "IMMEDIATE",
            "Machine ID": m["machine_id"],
            "Risk": m["risk"],
            "Health Score": m["health_score"]
        })

    # MEDIUM → queue
    for i, m in enumerate(priority_result["medium_queue"], start=1):
        display_data.append({
            "Priority": f"Queue {i}",
            "Machine ID": m["machine_id"],
            "Risk": m["risk"],
            "Health Score": m["health_score"]
        })

schedule_df = pd.DataFrame(display_data)

styled_schedule = schedule_df.style.set_table_styles([
    {'selector': 'td', 'props': [('background-color', '#1e1e1e'), ('color', 'white'), ('font-family', 'Courier New')]},
    {'selector': 'th', 'props': [('background-color', '#222'), ('color', 'var(--neon-cyan)'), ('font-family', 'Courier New')]}
])

st.dataframe(styled_schedule, use_container_width=True, height=300)
st.markdown("</div>", unsafe_allow_html=True)
