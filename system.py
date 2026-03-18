# 1. IMPORTS (SYSTEM DEPENDENCIES MODULE)

from core.predict import predict_machine  # ML model for health prediction
from core.calculations import (
    calculate_energy_waste,        # Energy inefficiency detection
    calculate_carbon_reduction,    # ESG carbon impact
    get_current_tariff_period,     # Current electricity tariff timing
    get_next_off_peak_time,        # Next cheapest time window
    calculate_maintenance_cost,    # Maintenance cost estimation
    calculate_production_recovery  # Business recovery impact
)

from core.agent import tariff_agent  # AI decision-making agent

# Standard libraries
import json
import random
import csv 
from datetime import datetime, timedelta

# 2. MACHINE PRIORITIZATION LOGIC
def prioritize_machines(machine_results, current_period):
    """
    PRIORITY RULES:

    1. Off-Peak (cheapest electricity period):
    → All machines can be repaired
    → Sort by:
        - Lowest health score (worst condition first)
        - First Come First Served 

    2. Peak / Shoulder (expensive electricity):
    → High Risk → Immediate repair (no queue)
    → Medium Risk → Queue based on priority
    """

    # Add index for First Come, First Served 
    for i, m in enumerate(machine_results):
        m["arrival_order"] = i

    # OFF-PEAK LOGIC
    if current_period == "Off-Peak":
        sorted_list = sorted(
            machine_results,
            key=lambda x: (x["health_score"], x["arrival_order"])
        )
        return sorted_list
    
    # PEAK / SHOULDER LOGIC
    else:
        high_risk = sorted(
            [m for m in machine_results if m["risk"] == "High"],
            key=lambda x: -x["failure_prob"]
        )

        medium_risk = [m for m in machine_results if m["risk"] == "Medium"]

        medium_sorted = sorted(
            medium_risk,
            key=lambda x: (x["health_score"], x["arrival_order"])
        )

        return {
            "high_priority": high_risk,
            "medium_queue": medium_sorted
        }
        
# 3. DATA LOADER (CSV INPUT)
def load_machine_data(csv_file="machine_data.csv"): 

    machines = []

    with open(csv_file, mode="r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            machines.append({
                "machine_id": row["machine_id"],  
                "air_temperature": float(row["air_temperature"]),
                "process_temperature": float(row["process_temperature"]),
                "rotational_speed": float(row["rotational_speed"]),
                "torque": float(row["torque"]),
                "tool_wear": float(row["tool_wear"])
            })

    return machines

# 4. CORE PIPELINE (CORE AI DECISION FLOW)
def run_system(csv_file="machine_data.csv"): 

    # LOAD MACHINE DATA
    machines = load_machine_data(csv_file)  

    results = []

    # Loop through each machine
    for machine in machines:
        
        # ML Prediction
        machine_features = [   
            machine["air_temperature"],
            machine["process_temperature"],
            machine["rotational_speed"],
            machine["torque"],
            machine["tool_wear"]
        ]

        # Predict: health_score (machine condition), failure probability, risk level (Low / Medium / High)
        health_score, prob, risk = predict_machine(machine_features)  

        # Energy Analysis
        torque = machine["torque"]
        speed = machine["rotational_speed"]

        waste, energy_level = calculate_energy_waste(torque, speed)

        # Electricity tariff rates (TNB Malaysia model)
        PEAK_RATE = 0.60
        OFF_PEAK_RATE = 0.20

        # Potential cost saving if shifted to Off-Peak
        cost_saving = waste * (PEAK_RATE - OFF_PEAK_RATE)

        # Carbon/ ESG Analysis
        current_carbon, optimized_carbon, carbon_reduction = calculate_carbon_reduction(waste)

        # Agent Decision
        decision = tariff_agent(
            machine_data=machine_features,  
            torque=torque,
            speed=speed
        )

        # Result aggregation 
        result = {

            "machine_id": machine["machine_id"], 

            "health_score": health_score,
            "risk": risk,

            "energy_waste": waste,
            "energy_level": energy_level,

            "current_carbon": current_carbon,
            "optimized_carbon": optimized_carbon,
            "carbon_reduction": carbon_reduction,

            "estimated_cost_saving": cost_saving,

            "agent_decision": decision,

            "failure_probability": prob
        }

        results.append(result)

    return results

# 5. Multi-Machine Simulation
# Simulating predictions and calculations across multiple machines
def simulate_multiple_machines(num_machines=5):

    machines = []

    for i in range(num_machines):

        torque = random.randint(30,50)
        speed = random.randint(1400,1600)

        # ML Prediction 
        health_score, prob, risk = predict_machine()

        # Energy Waste Calculation
        waste, energy_level = calculate_energy_waste(torque, speed)

        # Store simulated machine data
        machines.append({
            "machine_id": f"M{i+1}",
            "health_score": health_score,
            "failure_prob": prob,
            "risk": risk,
            "energy_waste": waste,
            "energy_level": energy_level
        })

    return machines

# 6. Filter (Keep only the machines that require repair)
def filter_actionable_machines(machines):
    return [m for m in machines if m["risk"] != "Low"]

# 7. Maintenance Scheduler（维修调度系统）
# Generate a maintenance priority plan
def generate_maintenance_schedule(machines):

    # Sort machines based on:
    # 1. Risk level (High first)
    # 2. Failure probability (higher = more urgent)
    sorted_machines = sorted(
    machines,
        key=lambda x: (
            0 if x["risk"] == "High" else 1,
            -x["failure_prob"]
        )
    )
    schedule = []

    # Assign priority ranking (1 = highest priority)
    for position, machine in enumerate(sorted_machines, start=1):

        schedule.append({
            "priority": position,
            "machine_id": machine["machine_id"],
            "risk": machine["risk"],
            "failure_probability": round(machine["failure_prob"]*100,2)
        })

    return schedule

# Assign maintenance time
def assign_maintenance_time(schedule, start_hour=22):

    # Set starting time (default: 10:00 PM - Off-Peak period)
    start_time = datetime.now().replace(
        hour=start_hour,
        minute=0,
        second=0,
        microsecond=0
    )

    planned_schedule = []

    # Assign time slots sequentially
    for index, item in enumerate(schedule):

        # Each maintenance takes 30 minutes
        maintenance_time = start_time + timedelta(minutes=30*index)

        planned_schedule.append({
            "priority": item["priority"],
            "machine_id": item["machine_id"],
            "risk": item["risk"],
            "failure_probability": item["failure_probability"],
            "maintenance_time": maintenance_time.strftime("%H:%M")
        })

    return planned_schedule
    

# 8. ESG Report Generator (Bursa Malaysia ESG Standard Report)
def generate_esg_report(result):

    # Extract agent decision for report from MCP
    mcp = result["agent_decision"]

    report = {

    "machine_id": result["machine_id"],

    # Timestamp of report generation
    "report_generated_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

    # ESG Compliance Statement
    "bursa_malaysia_esg_statement":  
    f"This AI-driven predictive maintenance system improved operational energy efficiency "
    f"and reduced estimated carbon emissions by {round(result['carbon_reduction'],2)} kg CO2. "
    f"The optimization of electricity tariff scheduling and machine maintenance strategy "
    f"supports Bursa Malaysia ESG disclosure requirements for sustainable industrial operations.",

    # Detailed Metrics
    "environmental_metrics": {
            "energy_waste_detected_kwh": round(result["energy_waste"],2),
            "carbon_emission_before_kg": round(result["current_carbon"],2),
            "carbon_emission_after_kg": round(result["optimized_carbon"],2),
            "carbon_reduction_kg": round(result["carbon_reduction"],2)
        },

        "financial_impact": {
            "estimated_energy_cost_saving_rm": round(result["estimated_cost_saving"],2)
        },

        "ai_maintenance_decision": {
            "decision": mcp.get("decision","Not Applicable"),
            "tariff_strategy": mcp.get("tariff_advice","Not Applicable"),
            "current_tariff_period": mcp.get("current_tariff_period","Not Applicable")
        }
    }

    # Save JSON report
    filename = f"esg_report_{result['machine_id']}.json" 

    with open(filename,"w") as f:
        json.dump(report,f,indent=4)

    # Generate a TXT report
    with open("esg_report.txt","a") as f:

        f.write("[Bursa Malaysia ESG Standard Report - SME Draft]\n\n")

        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d')}\n")

        f.write(
            f"Total Carbon Reduction: {result['carbon_reduction']:.2f} kg CO2\n"
        )

        f.write(
            f"Energy Efficiency Impact: Saved RM {result['estimated_cost_saving']:.2f}\n"
        )

        f.write(
            "Compliance Note: This machine optimization aligns with E1 (GHG Emissions)\n"
        )

        f.write("\n=====================================\n\n")
    
        f.write("Bursa Malaysia ESG Contribution Draft\n")
        f.write("=====================================\n\n")

        f.write(f"Report Generated: {report['report_generated_time']}\n\n")

        f.write("Environmental Impact\n")
        f.write("---------------------\n")

        f.write(f"Energy Waste Detected: {result['energy_waste']:.2f} kWh\n")
        f.write(f"Carbon Emission Before Optimization: {result['current_carbon']:.2f} kg CO2\n")
        f.write(f"Carbon Emission After Optimization: {result['optimized_carbon']:.2f} kg CO2\n")
        f.write(f"Carbon Reduction Achieved: {result['carbon_reduction']:.2f} kg CO2\n\n")

        f.write("Financial Impact\n")
        f.write("-----------------\n")

        f.write(f"Estimated Energy Cost Saving: RM {result['estimated_cost_saving']:.2f}\n\n")

        f.write("AI Maintenance Decision\n")
        f.write("------------------------\n")

        f.write(f"Decision: {mcp.get('decision','Not Applicable')}\n")
        f.write(f"Tariff Strategy: {mcp.get('tariff_advice','Not Applicable')}\n")
        f.write(f"Current Tariff Period: {mcp.get('current_tariff_period','Not Applicable')}\n\n")

        f.write("Bursa Malaysia ESG Statement\n")
        f.write("-----------------------------\n")

        f.write(report["bursa_malaysia_esg_statement"])

# 9. Main System Execution（系统入口）
if __name__ == "__main__":

    # Run Core AI System
    
    # Process all machines from dataset
    results = run_system()  

    # Store machines for scheduling later
    machines = []  

    # Get current electricity tariff period
    current_period, _ = get_current_tariff_period()
    
    # Process each machine
    for i, result in enumerate(results):   

        # Display header for each machine
        print(f"\n==============================")
        print(f"Machine {i+1} Smart Maintenance Report")
        print(f"==============================")

        # Basic machine metrics
        print(f"Machine Health Score: {result['health_score']}")
        print(f"Failure Risk Level: {result['risk']}")
        print(f"Energy Waste Amount: {result['energy_waste']:.2f} kWh")
        print(f"Estimated Cost Savings: RM {result['estimated_cost_saving']:.2f}")
        print(f"Current Carbon Emission: {result['current_carbon']:.2f} kg")
        print(f"Carbon After Maintenance: {result['optimized_carbon']:.2f} kg")
        print(f"Carbon Reduction Potential: {result['carbon_reduction']:.2f} kg")
        print()

        generate_esg_report(result)
        
        # Add to the priority list 
        machines.append({
            "machine_id": result["machine_id"],
            "failure_prob": result["failure_probability"],
            "health_score": result["health_score"],
            "risk": result["risk"],
        })

        # Agent Decision
        mcp = result['agent_decision']

        print(f"Maintenance Decision: {mcp['decision']}")
        print(f"Reason: {mcp['reason']}")
        print(f"Cause: {mcp['cause']}")
        print(f"Solution: {mcp['solution']}")
        print(f"Tariff Strategy: {mcp['tariff_advice']}")
        print(f"Suggested Time: {mcp['suggested_time']}")
        
        # Maintenance Cost
        maintenance_cost = calculate_maintenance_cost(
            result["health_score"],
            result["energy_waste"]
        )

        # ROI Analysis
        if result["risk"] == "Low":

            roi_result = {
                "maintenance_cost": 0,
                "old_machine_total_cost": 0,
                "new_machine_monthly_payment": 0,
                "roi_decision": "Not Applicable",
                "roi_reason": "Machine condition healthy"
            }

        else:

            roi_result = {
                "maintenance_cost": mcp.get("maintenance_cost", maintenance_cost),
                "old_machine_total_cost": mcp.get("old_machine_cost", 0),
                "new_machine_monthly_payment": mcp.get("new_machine_payment", 0),
                "roi_decision": mcp.get("roi_decision", "Not Applicable"),
                "roi_reason": mcp.get("roi_reason", "Not Applicable")
            }

        # Production Recovery
        if result["risk"] == "Low":

            recovery = {
                "production_loss_avoided": 0,
                "electricity_saving": 0,
                "carbon_saving": 0
            }

        else:

            recovery = calculate_production_recovery(
                result["energy_waste"],
                current_period,
                result["risk"]
            )

        # Prevent none values for electricity saving
        if recovery["electricity_saving"] is None:
            recovery["electricity_saving"] = 0

        # Time optimization (Off-Peak)
        recommended_time = mcp.get("suggested_time", "Not Applicable") 
        if "22:00-08:00" in recommended_time:
            recommended_time = get_next_off_peak_time()
        
        print()
        
        # Final AI decision summary
        print("=== AI Intelligent Decision Results ===")

        print(f"Health Score: {result['health_score']}")
        print(f"Failure Probability: {result['failure_probability']*100:.2f}%") 
        print(f"Energy Waste: {result['energy_waste']:.2f} kWh")

        tariff_period = mcp.get("current_tariff_period", "Not Applicable")
        tariff_rate = mcp.get("current_rate", "Not Applicable")
        
        if tariff_period == "Not Applicable":
            print(f"Current Tariff Period: Not Applicable")
        else:
            print(f"Current Tariff Period: {tariff_period} ({tariff_rate})")

        cost_saving_display = mcp.get(
            'estimated_cost_saving',
            result['estimated_cost_saving']
        )

        print(f"Estimated Cost Savings: {cost_saving_display}")
        print(f"Carbon Emission: {mcp.get('carbon', result['current_carbon'])}")
        print(f"Maintenance Decision: {mcp.get('decision', 'Not Applicable')}")
        print(f"Electricity Tariff Strategy Recommendation: {mcp.get('tariff_advice', 'Not Applicable')}")
        print(f"Recommended Maintenance Time: {recommended_time}")
        print()

        # ROI Output
        print("=== Asset ROI Analysis ===")

        print(f"Estimated Maintenance Cost: RM {roi_result['maintenance_cost']:.2f}")
        print(f"Old Machine Monthly Cost: RM {roi_result['old_machine_total_cost']:.2f}")
        print(f"New Machine Monthly Payment: RM {roi_result['new_machine_monthly_payment']:.2f}")
        print(f"ROI Decision: {roi_result['roi_decision']}")
        print(f"ROI Reason: {roi_result['roi_reason']}")
        print()

        # Production Recovery Output
        print("=== AI Production Recovery Optimizer ===")

        print(f"Production Loss Avoided: RM {recovery['production_loss_avoided']:,.2f}")
        print(f"Electricity Saving: RM {recovery['electricity_saving']:,.2f}")
        print(f"Carbon Saving: {recovery['carbon_saving']:,.2f} kg CO2")
        print()

    # Maintenance Scheduler
    # Filter only machines that need action (Medium and High risk)
    machines = filter_actionable_machines(machines)

    print("=== Maintenance Priority Schedule (Off-Peak Repair Queue) ===")

    current_period, _ = get_current_tariff_period()
    priority_result = prioritize_machines(machines, current_period)
    
    if current_period == "Off-Peak":

        # All machines scheduled in priority order
        for i, m in enumerate(priority_result, start=1):
            print(
                f"Priority {i} - Machine {m['machine_id']} | "
                f"Risk: {m['risk']} | "
                f"Health Score: {m['health_score']}"
            )

    else:
        # Peak/Shoulder logic:
        # High risk → immediate
        # Medium risk → queue

        print("\n=== IMMEDIATE MAINTENANCE (HIGH RISK) ===")

        print("\n=== IMMEDIATE MAINTENANCE ===")

        high_list = [m["machine_id"] for m in priority_result["high_priority"]]

        print(", ".join(high_list))

        print("\n=== QUEUE ===")

        queue_list = [m["machine_id"] for m in priority_result["medium_queue"]]

        print(", ".join(queue_list))

    print("\nESG Report Generated:")
    print(" - esg_report.json")
    print(" - esg_report.txt")