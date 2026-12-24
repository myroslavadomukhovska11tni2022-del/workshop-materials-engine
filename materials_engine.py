def compute_material_with_allowance(net_area_m2: float, allowance_percent: float = 10.0) -> float:
    if net_area_m2 < 0.0 or allowance_percent < 0.0:
        raise ValueError("Negative values are not allowed.")
    return round(net_area_m2 * (1.0 + allowance_percent / 100.0), 4)

def estimate_unit_cost(material_cost: float, consumables_cost: float, overhead_rate: float = 0.0) -> dict:
    if material_cost < 0.0 or consumables_cost < 0.0 or overhead_rate < 0.0:
        raise ValueError("Negative values are not allowed.")
    direct_cost = material_cost + consumables_cost
    return {
        "direct_cost": round(direct_cost, 2),
        "total_cost": round(direct_cost * (1.0 + overhead_rate), 2),
    }
