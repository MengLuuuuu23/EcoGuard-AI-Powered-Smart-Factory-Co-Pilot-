# 🌱 EcoGuard AI

### AI-Powered Predictive Maintenance & ESG Optimization System

---

## 🏆 Problem Statement

Industrial machines often:

* ❌ Fail unexpectedly → costly downtime
* ❌ Waste energy during peak tariff hours
* ❌ Lack ESG tracking → poor sustainability reporting

This leads to **high operational cost + carbon emissions + inefficiency**.

---

## 💡 Our Solution

**EcoGuard AI** is an intelligent system that combines:

* 🤖 Machine Learning (failure prediction)
* ⚡ Energy optimization (TNB tariff-aware)
* 🌍 ESG reporting (carbon + sustainability insights)

👉 Delivering **smarter maintenance decisions + lower cost + greener operations**

---

## 🚀 Key Features

### 🔍 Predictive Maintenance (ML)

* Random Forest model trained on industrial dataset
* Outputs:

  * Health Score (0–100)
  * Failure Probability
  * Risk Level (Low / Medium / High)

---

### ⚡ Energy Optimization (TNB Tariff-Aware)

* Detects energy waste using:

  * Torque
  * Rotational speed
* Applies Malaysia tariff:

  * Peak: RM 0.60
  * Shoulder: RM 0.40
  * Off-Peak: RM 0.20

---

### 🤖 AI Decision Engine (MCP)

* Smart actions:

  * 🔴 Immediate Maintenance
  * 🟡 Delay to Off-Peak
  * 🟢 No Maintenance
* Hybrid system (ML + Rule-based AI)

---

### 🌍 ESG Reporting

* Auto-generates:

  * Carbon reduction (kg CO₂)
  * Energy savings (RM)
  * Bursa Malaysia ESG statements

---

### 📊 Interactive Dashboard

* Built with Streamlit
* Real-time analytics
* Multi-machine monitoring
* KPI tracking (Cost, Carbon, Risk)

---

## 🧠 System Architecture

```
Machine Data (CSV)
        ↓
ML Prediction (Health + Failure)
        ↓
Energy Analysis (Waste + Cost)
        ↓
AI Decision Engine (MCP)
        ↓
ESG Report Generation
        ↓
Streamlit Dashboard
```

---

## ⚡ Quick Start (FOR JUDGES – 10 SECONDS)

```bash
pip install streamlit pandas plotly scikit-learn joblib pillow numpy
streamlit run app.py
```

👉 Then open: http://localhost:8501

✅ That’s it — system runs instantly.

---

## ⚙️ Full Setup Guide

### 1. Clone Project

```bash
git clone <your-repo-link>
cd PYTHON-LEARNING
```

---

### 2. Install Dependencies

```bash
pip install streamlit pandas plotly scikit-learn joblib pillow numpy
```

---

### 3. Train Model (if missing)

```bash
cd ml
python train_model.py
cd ..
```

---

### 4. Run Backend (Optional)

```bash
python system.py
```

---

### 5. Run Dashboard

```bash
streamlit run app.py
```

---

## 📂 Project Structure

```
PYTHON-LEARNING/
│
├── core/
│   ├── agent.py              # AI decision agent
│   ├── calculations.py       # Energy & ESG logic
│   ├── predict.py            # ML prediction
│
├── data/
│   └── ai4i2020.csv          # Training dataset
│
├── mcp/
│   ├── mcp_client.py         # Decision engine
│   └── maintenance_knowledge.json
│
├── ml/
│   └── train_model.py        # Model training
│
├── models/
│   └── model.pkl             # Trained model
│
├── app.py                    # Streamlit UI
├── system.py                 # Core pipeline
├── machine_data.csv          # Input data
├── esg_report.json           # Output report
├── esg_report_M*.json        # Machine reports
├── logo.png
└── README.md
```

---

## 📥 Input Format

**machine_data.csv**

| machine_id | air_temperature | process_temperature | rotational_speed | torque | tool_wear |
|------------|-----------------|---------------------|------------------|--------|-----------|
| M1         | 298             | 308                 | 1500             | 40     | 10        |
| M2         | 310             | 320                 | 1700             | 60     | 25        |
| M3         | 315             | 325                 | 1800             | 70     | 30        |
| M4         | 290             | 300                 | 1400             | 35     | 5         |
| M5         | 320             | 330                 | 1900             | 80     | 35        |
| M6         | 308             | 318                 | 1680             | 58     | 22        |
| M7         | 300             | 310                 | 1500             | 85     | 50        |
| M8         | 298             | 308                 | 1700             | 60     | 18        |
| M9         | 310             | 320                 | 1650             | 60     | 25        |        |

---

## 📤 Output

### ESG Report (JSON)

* Carbon reduction (kg CO₂)
* Energy savings (RM)
* AI maintenance decision

### Dashboard Insights

* Machine health status
* Risk classification
* Cost optimization
* Carbon impact

---

## 🧩 Decision Logic

| Risk Level | Action                |
| ---------- | --------------------- |
| 🔴 High    | Immediate Maintenance |
| 🟡 Medium  | Delay to Off-Peak     |
| 🟢 Low     | No Maintenance        |

---

## 🌟 Why This Project Stands Out

* ✅ Combines **ML + Energy + ESG + AI Agent**
* ✅ Uses **real-world Malaysia TNB tariff**
* ✅ Generates **Bursa Malaysia ESG reports**
* ✅ Supports **multi-machine optimization**
* ✅ Real-time, explainable decisions

---

## 📊 Impact

* 💰 Reduce operational cost
* ⚡ Improve energy efficiency
* 🌍 Lower carbon emissions
* 🏭 Increase machine reliability

---

---

## 💼 Business Value (Why This Wins)

EcoGuard AI is not just a technical solution — it delivers **real, measurable business impact** for industrial companies.

### 💰 1. Cost Reduction

* Reduces unnecessary maintenance through predictive insights
* Shifts operations to **Off-Peak electricity hours**
* Minimizes downtime losses

👉 Estimated savings: **10–30% reduction in energy & maintenance costs**

---

### ⚡ 2. Energy Efficiency Optimization

* Identifies energy waste in real-time
* Optimizes machine usage based on **TNB tariff structure**

👉 Helps factories operate at **maximum efficiency with lower energy bills**

---

### 🌍 3. ESG & Compliance Advantage

* Automatically generates **Bursa Malaysia ESG-ready reports**
* Tracks carbon reduction and sustainability metrics

👉 Helps companies:

* Meet ESG reporting requirements
* Improve sustainability ratings
* Attract investors

---

### 🏭 4. Operational Reliability

* Prevents unexpected machine failures
* Prioritizes high-risk machines intelligently

👉 Leads to:

* Higher production uptime
* More stable operations

---

### 📈 5. Scalability & Real-World Adoption

* Can be deployed across:

  * Multiple machines
  * Entire factories
  * Industrial plants

👉 Future potential:

* SaaS platform for manufacturing industry
* Integration with IoT sensors & smart factories

---

### 🧠 6. Competitive Advantage

EcoGuard AI transforms traditional maintenance into:

👉 **AI-driven, cost-aware, and sustainability-focused decision making**

This gives companies a **strategic edge** in:

* Cost efficiency
* ESG compliance
* Smart manufacturing

---

🚀 **In short: EcoGuard AI saves money, reduces carbon, and makes factories smarter.**

---


## 🔮 Future Improvements

* IoT real-time sensor integration
* Cloud deployment (AWS / Azure)
* Advanced ML / Deep Learning
* Live ESG dashboards
* Multi-factory scalability

---

## 👨‍💻 Authors

**EcoGuard AI Team – Hackathon Project**

* Geng Qingxun — Frontend 
* Ong Hui Min — Backend / Integration
* Chen Xiaojing — Lead Developer / AI Engineer
---

## 📜 Authorisation

This project is **originally developed by the EcoGuard AI Team**.

✔ Designed and implemented by the team
✔ Uses Machine Learning, AI, and ESG analytics
✔ No plagiarism or external copied system

---

## 🏁 Final Note for Judges

👉 Run this:

```bash
streamlit run app.py
```

You will see:

* Real-time AI decisions
* ESG insights
* Cost & carbon optimization

---

🚀 **EcoGuard AI = Smarter Maintenance + Lower Cost + Greener Future**
