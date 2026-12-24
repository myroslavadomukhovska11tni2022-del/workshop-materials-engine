"""!
@file materials_engine.py
@brief Доменний модуль розрахунків для курсу трудового навчання, технологій та інформатики.
"""
from dataclasses import dataclass
from typing import Dict, Tuple
@dataclass(frozen=True)
class CuttingPlan:
    """! Результат розрахунку розкрою листового матеріалу."""
    parts_per_sheet: int
    sheets_required: int
    utilization_ratio: float
def compute_material_with_allowance(
    net_area_m2: float,
    allowance_percent: float = 10.0,
) -> float:
    """!
    @brief Обчислює нормативну площу матеріалу з урахуванням припуску на обробку.
    @param net_area_m2 Корисна площа деталі або виробу (м^2), >= 0.
    @param allowance_percent Відсоток технологічного припуску, >= 0.
    @return Нормативна площа, округлена до 4 знаків після коми.
    """
    if net_area_m2 < 0.0 or allowance_percent < 0.0:
        raise ValueError("Аргументи розрахунку не можуть бути від'ємними.")
    gross_area = net_area_m2 * (1.0 + allowance_percent / 100.0)
    return round(gross_area, 4)
def plan_sheet_cutting(
    sheet_area_m2: float,
    part_area_m2: float,
    required_parts: int,
) -> CuttingPlan:
    """!
    @brief Розраховує кількість заготовок на лист, потребу в листах та коефіцієнт КВМ.
    @param sheet_area_m2 Площа стандартного листа (м^2), > 0.
    @param part_area_m2 Площа однієї заготовки (м^2), > 0.
    @param required_parts Потрібна кількість деталей, >= 1.
    @return Структура CuttingPlan з параметрами розкрою.
    """
    if sheet_area_m2 <= 0.0 or part_area_m2 <= 0.0:
        raise ValueError("Площі листа та деталі повинні бути додатними.")
    if required_parts < 1:
        raise ValueError("Кількість деталей має бути не меншою за 1.")
    parts_per_sheet = int(sheet_area_m2 // part_area_m2)
    if parts_per_sheet < 1:
        raise ValueError("Деталь не вміщується у вибраний лист матеріалу.")
    sheets_required = (required_parts + parts_per_sheet - 1) // parts_per_sheet
    used_area = parts_per_sheet * part_area_m2
    utilization_ratio = round(used_area / sheet_area_m2, 4)
    return CuttingPlan(
        parts_per_sheet=parts_per_sheet,
        sheets_required=sheets_required,
        utilization_ratio=utilization_ratio,
    )
def estimate_unit_cost(
    material_cost: float,
    consumables_cost: float,
    overhead_rate: float = 0.0,
) -> Dict[str, float]:
    """!
    @brief Обчислює собівартість одиниці виробу з урахуванням накладних витрат.
    @param material_cost Прямі витрати на основний матеріал, >= 0.
    @param consumables_cost Витрати на кріплення та витратні матеріали, >= 0.
    @param overhead_rate Частка накладних витрат (наприклад, 0.15 для 15%), >= 0.
    @return Словник із базовою та повною собівартістю.
    """
    if material_cost < 0.0 or consumables_cost < 0.0 or overhead_rate < 0.0:
        raise ValueError("Вартісні параметри не можуть бути від'ємними.")
    direct_cost = material_cost + consumables_cost
    total_cost = direct_cost * (1.0 + overhead_rate)
    return {
        "direct_cost": round(direct_cost, 2),
        "total_cost": round(total_cost, 2),
    }
def summarize_batch_weights(items: Tuple[Tuple[str, int, float], ...]) -> Dict[str, float]:
    """!
    @brief Агрегує сумарну масу партії за кодами матеріалів.
    @param items Кортеж записів (material_code, quantity, unit_weight_kg).
    @return Словник {material_code: total_weight_kg}.
    """
    totals: Dict[str, float] = {}
    for code, qty, unit_weight in items:
        if qty < 0 or unit_weight < 0.0:
            raise ValueError("Кількість і маса не можуть бути від'ємними.")
        totals[code] = round(totals.get(code, 0.0) + qty * unit_weight, 4)
    return totals
