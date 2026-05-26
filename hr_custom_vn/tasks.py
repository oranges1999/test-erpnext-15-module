# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import today, getdate, add_years


def update_insurance_rates():
    """
    Cập nhật tỷ lệ bảo hiểm hàng năm.
    Chạy tự động vào 00:00 ngày 1 tháng 1 hàng năm.
    CRON: 0 0 1 1 *
    """
    current_year = getdate(today()).year

    # Lấy tỷ lệ BH của năm hiện tại
    active_rate = frappe.db.get_value(
        "Insurance Rate",
        {"year": current_year, "is_active": 1},
        ["social_insurance_rate", "health_insurance_rate",
         "unemployment_insurance_rate", "max_salary_cap"],
        as_dict=True
    )

    if not active_rate:
        # Tạo mới nếu chưa có
        prev_year_rate = frappe.db.get_value(
            "Insurance Rate",
            {"year": current_year - 1, "is_active": 1},
            ["social_insurance_rate", "health_insurance_rate",
             "unemployment_insurance_rate", "max_salary_cap"],
            as_dict=True
        )
        if prev_year_rate:
            rate = frappe.get_doc({
                "doctype": "Insurance Rate",
                "year": current_year,
                "social_insurance_rate": prev_year_rate.social_insurance_rate,
                "health_insurance_rate": prev_year_rate.health_insurance_rate,
                "unemployment_insurance_rate": prev_year_rate.unemployment_insurance_rate,
                "max_salary_cap": prev_year_rate.max_salary_cap,
                "is_active": 1,
                "notes": "Tự động tạo từ năm trước"
            })
            rate.insert()
            frappe.log_error(f"Insurance rate for {current_year} created automatically")
