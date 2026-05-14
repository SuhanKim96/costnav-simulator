import random


def calculate_pedestrian_cost(config: dict) -> float:
    """
    Determines AIS injury level and returns associated cost.
    Source: CostNav paper Table 4 - NHTSA AIS injury scale
    Robot is light (50kg) and slow (6km/h) so AIS0 dominates.
    """
    rand = random.random()

    if rand < config["ais0_probability"]:
        return config["ais0_cost"]
    elif rand < config["ais0_probability"] + config["ais1_probability"]:
        return config["ais1_cost"]
    elif rand < config["ais0_probability"] + config["ais1_probability"] + config["ais2_probability"]:
        return config["ais2_cost"]
    else:
        return config["ais3_cost"]


def run_episode(config: dict) -> dict:
    """
    Simulates a single delivery episode and returns cost/revenue breakdown.
    Mirrors CostNav's OPEX structure (Table 6).
    """
    revenue = config["delivery_revenue"]
    events = []

    # --- Electricity cost (always occurs) ---
    electricity_cost = config["electricity_rate"] * 0.01

    # --- Timeout check (if timeout, revenue = 0) ---
    if random.random() < config["timeout_probability"]:
        events.append("timeout")
        return {
            "revenue": 0.0,
            "electricity": electricity_cost,
            "service_compensation": config["delivery_refund_cost"],
            "pedestrian": 0.0,
            "repair": 0.0,
            "total_cost": electricity_cost + config["delivery_refund_cost"],
            "profit": -(electricity_cost + config["delivery_refund_cost"]),
            "events": events
        }

    # --- Food spoilage ---
    service_compensation = 0.0
    if random.random() < config["spill_probability"]:
        service_compensation = config["food_refund_cost"]
        events.append("spill")

    # --- Pedestrian cost (always occurs, robot always near pedestrians) ---
    # Even without collision, slow robot interaction incurs minor cost
    # Source: CostNav models pedestrian cost per run, not just per collision
    pedestrian_cost = config["ais0_cost"] * 0.01  # $3.80 baseline per run

    # --- Collision (additional pedestrian + repair cost) ---
    repair_cost = 0.0
    if random.random() < config["collision_probability"]:
        pedestrian_cost += calculate_pedestrian_cost(config)
        repair_cost = config["robot_cost"] * 0.15 / 18250
        events.append("collision")

    # --- Total ---
    total_cost = electricity_cost + service_compensation + pedestrian_cost + repair_cost
    profit = revenue - total_cost

    return {
        "revenue": revenue,
        "electricity": electricity_cost,
        "service_compensation": service_compensation,
        "pedestrian": pedestrian_cost,
        "repair": repair_cost,
        "total_cost": total_cost,
        "profit": profit,
        "events": events
    }