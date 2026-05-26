# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class VietnamHoliday(Document):
    def validate(self):
        self.validate_unique_holiday()

    def validate_unique_holiday(self):
        existing = frappe.db.exists(
            "Vietnam Holiday",
            {
                "holiday_date": self.holiday_date,
                "type": self.type,
                "name": ["!=", self.name]
            }
        )
        if existing:
            frappe.throw(f"Ngày lễ {self.holiday_date} - {self.type} đã tồn tại")
