# Import machine learning prediction module
from core.predict import predict_machine
# Import energy and tariff-related calculations
from core.calculations import (
    calculate_energy_waste,
    get_current_tariff_period
)

# Import MCP (Multi-Component Platform) router for decision-making
from mcp.mcp_client import mcp_router

def tariff_agent(machine_data, torque, speed):

    # 1. ML Prediction
    health_score, prob, risk = predict_machine(machine_data)

    # 2. Energy Calculation
    waste, energy_level = calculate_energy_waste(torque, speed)

    # 3. Tariff
    current_period, _ = get_current_tariff_period()

    # 4. MCP Decision
    mcp_result = mcp_router("decision_support", {
        "prob": prob,
        "health_score": health_score,
        "energy_level": energy_level,
        "current_period": current_period,
        "waste": waste
    })

    return mcp_result