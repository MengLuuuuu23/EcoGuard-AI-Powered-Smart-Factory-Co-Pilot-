import joblib

# # 1. Model Loading (Load the trained model)
model = joblib.load("models/model.pkl")

# 2. Energy Tariff Configuration (Malaysia TNB TOU)
TNB_RATES = {
    "Peak": 0.60,      # 13:00-18:00
    "Shoulder": 0.40,  # 08:00-13:00, 18:00-22:00
    "Off-Peak": 0.20   # 22:00-08:00
}

# kg CO2 per kWh (AssumeD Value)
CARBON_FACTOR = 0.6 

# 3. Machine Health Assessment
# Calculate machine health score
def check_machine(machine_data):

    # Predict failure probability using the loaded model
    prob = model.predict_proba([machine_data])[0][1]

    # Calculate health score (0-100)
    health_score = int((1 - prob) * 100)

    # Determine risk level based on health score
    if health_score >= 90:
        risk = "Low"
    elif health_score >= 70:
        risk = "Medium"
    else:
        risk = "High"

    return health_score, prob, risk

# 4. Energy Waste Estimation
# Calculating energy wastage (simple simulation)
def calculate_energy_waste(torque, speed):

    # Energy consumption estimate
    waste = (torque * speed) / 10000

    if waste > 20:
        level = "High"
    elif waste > 10:
        level = "Medium"
    else:
        level = "Low"

    return waste, level

# 5. Carbon Emission Analysis
# Calculate carbon reduction
def calculate_carbon_reduction(waste):

    # Current carbon emissions
    current_carbon = waste * CARBON_FACTOR  

    # Assuming that waste is reduced by 80% following the repairs
    optimized_waste = waste * 0.2

    # Carbon emissions after repair
    optimized_carbon = optimized_waste * CARBON_FACTOR

    # Carbon reduction
    reduction = current_carbon - optimized_carbon

    return round(current_carbon,2), round(optimized_carbon,2), round(reduction,2)

# 6. Cost Saving Estimation
# Calculate cost saving
def calculate_cost_saving(waste):
    
    # Calculate potential maximum cost saving (difference from peak to off-peak)
    # Use the rates from TNB_RATES
    saving = waste * (TNB_RATES["Peak"] - TNB_RATES["Off-Peak"])
    return round(saving, 2)

# 7. Real-Time Tariff Detection
# Get current tariff period (MVP version: based on current time)
def get_current_tariff_period():
    from datetime import datetime
    current_hour = datetime.now().hour

    # TNB TOU (Time-of-Use) rates - Malaysia
    # Peak: 13:00-18:00 (1pm-6pm)
    # Shoulder: 08:00-13:00 (8am-1pm), 18:00-22:00 (6pm-10pm)
    # Off-peak: 22:00-08:00 (10pm-8am)

    if 13 <= current_hour < 18:
        return "Peak", TNB_RATES["Peak"]   

    elif (8 <= current_hour < 13) or (18 <= current_hour < 22):
        return "Shoulder", TNB_RATES["Shoulder"]  

    else:
        return "Off-Peak", TNB_RATES["Off-Peak"]   

# 8. Delayed Maintenance Optimization
# Calculate cost saving from delaying maintenance (considering time-of-use differences)
def calculate_delayed_maintenance_saving(waste, current_period, delay_to_period="Off-Peak"):
    """
    Calculate the cost saving of delaying maintenance from the current period to the target period
    """
    # Get the rates for each period
    rates = TNB_RATES

    current_rate = rates.get(current_period, 0.40)
    target_rate = rates.get(delay_to_period, 0.20)

    # Cost saving = energy waste × (current rate - target rate)
    saving = waste * (current_rate - target_rate)
    return round(saving, 2)

# 9. Off-Peak Scheduling Recommendation
from datetime import datetime, timedelta

def get_next_off_peak_time():
    """
    Calculate next Off-Peak time
    Assume Off-Peak: 22:00 - 08:00
    """

    now = datetime.now()

    off_peak_start = now.replace(hour=22, minute=0, second=0, microsecond=0)

    # If currently off-peak
    if now.hour >= 22 or now.hour < 8:
        return "Now (Currently Off-Peak)"

    # If currently is peak
    if now < off_peak_start:
        return off_peak_start.strftime("%H:%M")

    # If already passed today's off-peak, calculate for tomorrow
    tomorrow = off_peak_start + timedelta(days=1)
    return tomorrow.strftime("%H:%M")

# 10. Maintenance Cost Modeling
# Calculate maintenance cost
def calculate_maintenance_cost(health_score, waste):
    """
    Simulate estimated maintenance cost based on machine health
    """

    # Base maintenance cost
    base_repair_cost = 500

    # The lower the health score, the more expensive the repair
    health_penalty = (100 - health_score) * 5

    # Additional loss due to energy waste
    energy_penalty = waste * 10

    total_maintenance_cost = base_repair_cost + health_penalty + energy_penalty

    return round(total_maintenance_cost, 2)

# 11. Repair vs Replacement Decision (ROI Analysis)
# Calculate ROI for repair vs replacement
def calculate_replacement_roi(maintenance_cost, waste, current_period):

# Compare repair cost with replacement cost, provide ROI decision advice

    # Assume new machine monthly payment
    new_machine_monthly_payment = 1200

    # The costs of energy wastage
    energy_cost = waste * TNB_RATES[current_period]

    total_old_machine_cost = maintenance_cost + energy_cost

    if total_old_machine_cost > new_machine_monthly_payment:

        decision = "Replacement Advised"
        roi_message = (
            f"Old machine cost RM {round(total_old_machine_cost,2)} "
            f"exceeds new machine monthly payment RM {new_machine_monthly_payment}"
        )

    else:

        decision = "Repair Recommended"
        roi_message = (
            f"Repair is still economical. Estimated cost RM {round(total_old_machine_cost,2)}"
        )

    return {
        "maintenance_cost": maintenance_cost,
        "old_machine_total_cost": round(total_old_machine_cost,2),
        "new_machine_monthly_payment": new_machine_monthly_payment,
        "roi_decision": decision,
        "roi_reason": roi_message
    }

# 12. Production Recovery Analysis
# Calculate the production recovery potential from delaying maintenance
def calculate_production_recovery(waste, current_period, risk):

    # Assume machine production value per hour
    production_value_per_hour = 500
    maintenance_hours = 2

    # Current electricity prices
    current_rate = TNB_RATES.get(current_period, 0.40)
    off_peak_rate = TNB_RATES["Off-Peak"]

    # Electricity saving logic
    if risk == "High":
        electricity_saving = 0

    elif risk == "Medium":
        if current_period == "Off-Peak":
            electricity_saving = 0
        else:
            electricity_saving = waste * (current_rate - off_peak_rate)

    else:  # Low
        electricity_saving = 0

    # Reduction in carbon emissions
    carbon_saving = waste * CARBON_FACTOR * 0.5

    # Avoiding production losses
    production_loss_avoided = production_value_per_hour * maintenance_hours

    return {
        "production_loss_avoided": round(production_loss_avoided, 2),
        "electricity_saving": round(electricity_saving, 2),
        "carbon_saving": round(carbon_saving, 2)
    }
