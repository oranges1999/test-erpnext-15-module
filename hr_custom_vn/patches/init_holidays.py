# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import getdate


def execute():
    """Thêm danh sách ngày lễ Việt Nam mặc định"""
    holidays = [
        {"holiday_name": "Tết Dương lịch", "holiday_date": "2024-01-01", "type": "Dương lịch", "recurring_yearly": 1},
        {"holiday_name": "Ngày Giỗ Tổ Hùng Vương", "holiday_date": "2024-04-18", "type": "Âm lịch", "recurring_yearly": 1},
        {"holiday_name": "Ngày Chiến thắng", "holiday_date": "2024-04-30", "type": "Dương lịch", "recurring_yearly": 1},
        {"holiday_name": "Ngày Quốc tế Lao động", "holiday_date": "2024-05-01", "type": "Dương lịch", "recurring_yearly": 1},
        {"holiday_name": "Quốc khánh", "holiday_date": "2024-09-02", "type": "Dương lịch", "recurring_yearly": 1},
    ]

    for h in holidays:
        if not frappe.db.exists("Vietnam Holiday", {"holiday_name": h["holiday_name"]}):
            doc = frappe.get_doc({
                "doctype": "Vietnam Holiday",
                **h,
                "docstatus": 1
            })
            doc.insert()
            frappe.db.commit()
