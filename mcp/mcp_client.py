# Import required libraries
import json
import os

# Import calculation modules (cost, carbon, ROI, tariff)
from core.calculations import (
    calculate_carbon_reduction,
    calculate_maintenance_cost,
    calculate_replacement_roi,
    get_current_tariff_period,
    calculate_delayed_maintenance_saving
)

# 1. MCP ROUTER 

def mcp_router(route, payload):

    if route == "decision_support":
        return decision_support(payload)

    return {"error": "Unknown MCP route"}

# 2. LOAD RULES
def load_rules():
    base_dir = os.path.dirname(__file__)  
    path = os.path.join(base_dir, "maintenance_knowledge.json")

    with open(path, "r") as f:
        return json.load(f)

# 3. SIMPLE KNOWLEDGE BASE
def manual_search(data):

    problem = data.get("problem", "")

    knowledge_base = {
        "Machine likely to fail soon": {
            "cause": "Severe wear or overheating detected",
            "solution": "Immediate inspection required"
        },
        "Performance degradation detected": {
            "cause": "Component wear",
            "solution": "Schedule maintenance"
        },
        "No critical issue": {
            "cause": "Normal condition",
            "solution": "Continue monitoring"
        }
    }

    return knowledge_base.get(problem, {
        "cause": "Unknown",
        "solution": "Check manually"
    })

# 4. CORE DECISION ENGINE
def decision_support(data):

    rules_data = load_rules()

    # INPUTS
    prob = data["prob"]
    health_score = data["health_score"]
    energy_level = data["energy_level"]
    waste = data["waste"]
    current_period = data["current_period"]

    # CARBON
    current_carbon, optimized_carbon, carbon_reduction = calculate_carbon_reduction(waste)
    
    # TARIFF RATE
    _, current_rate = get_current_tariff_period()

    # COST SAVING (DELAY LOGIC)
    PEAK_RATE = 0.60
    OFF_PEAK_RATE = 0.20

    cost_saving = waste * (PEAK_RATE - OFF_PEAK_RATE)

    # MAINTENANCE + ROI
    maintenance_cost = calculate_maintenance_cost(health_score, waste)

    roi_result = calculate_replacement_roi(
        maintenance_cost,
        waste,
        current_period
    )

    # DECISION RULES
    decision = "No Maintenance Needed"
    reason = ""
    problem = ""
    tariff_advice = "Not Required"
    suggested_time = "Not Required"

    for rule in rules_data["rules"]:
        condition = rule["condition"]

        if condition == "else":
            decision = rule["decision"]
            reason = rule["reason"]
            problem = rule["problem"]

            tariff_advice = rule.get("tariff_strategy", "Not Required")
            suggested_time = rule.get("suggested_time", "Not Required")
            break

        if eval(condition):
            decision = rule["decision"]
            reason = rule["reason"]
            problem = rule["problem"]

            tariff_advice = rule.get("tariff_strategy", "Not Required")
            suggested_time = rule.get("suggested_time", "Not Required")
            break

    # TARIFF DISPLAY (AFTER decision)
    if decision == "No Maintenance Needed":
        current_tariff_period = "Not Applicable"
        current_rate_display = "Not Applicable"
    else:
        current_tariff_period = current_period
        current_rate_display = f"RM {current_rate}/kWh"
    
    # HIGH RISK → NO SAVING
    if decision == "Immediate Maintenance":
        cost_saving = 0

    # KNOWLEDGE BASE
    knowledge = manual_search({"problem": problem})

    # RETURN
    return {
        "decision": decision,
        "reason": reason,
        "problem": problem,

        "cause": knowledge["cause"],
        "solution": knowledge["solution"],

        "tariff_advice": tariff_advice,
        "suggested_time": suggested_time,

        "current_tariff_period": current_tariff_period,
        "current_rate": current_rate_display,

        "estimated_cost_saving": round(cost_saving, 2),

        "maintenance_cost": maintenance_cost,
        "old_machine_cost": roi_result.get("old_machine_total_cost", 0),
        "new_machine_payment": roi_result.get("new_machine_monthly_payment", 0),
        "roi_decision": roi_result.get("roi_decision", "Not Applicable"),
        "roi_reason": roi_result.get("roi_reason", "Not Applicable"),

        "carbon": f"{current_carbon:.2f} kg",
        "optimized_carbon": f"{optimized_carbon:.2f} kg",
        "carbon_reduction": f"{carbon_reduction:.2f} kg"
    }