# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe import _


@frappe.whitelist()
def calculate_insurance(salary, employee=None):
    """
    Tính các khoản bảo hiểm dựa trên lương cơ bản.
    Trả về dict: social_insurance, health_insurance, unemployment_insurance
    """
    current_year = frappe.utils.now_datetime().year

    rate = frappe.db.get_value(
        "Insurance Rate",
        {"year": current_year, "is_active": 1},
        ["social_insurance_rate", "health_insurance_rate",
         "unemployment_insurance_rate", "max_salary_cap"],
        as_dict=True
    )

    if not rate:
        frappe.msgprint(_("Chưa cấu hình tỷ lệ bảo hiểm cho năm {0}").format(current_year))
        return {
            "social_insurance": 0,
            "health_insurance": 0,
            "unemployment_insurance": 0,
            "total": 0
        }

    # Mức lương đóng BH không vượt quá mức trần
    capped_salary = min(salary, rate.max_salary_cap) if rate.max_salary_cap else salary

    social = capped_salary * rate.social_insurance_rate / 100
    health = capped_salary * rate.health_insurance_rate / 100
    unemployment = capped_salary * rate.unemployment_insurance_rate / 100

    return {
        "social_insurance": social,
        "health_insurance": health,
        "unemployment_insurance": unemployment,
        "total": social + health + unemployment
    }
