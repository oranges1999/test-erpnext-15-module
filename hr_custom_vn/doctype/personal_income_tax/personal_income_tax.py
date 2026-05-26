# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class PersonalIncomeTax(Document):
    def validate(self):
        self.validate_tax_table()

    def validate_tax_table(self):
        """Kiểm tra biểu thuế không bị trùng khoảng thu nhập"""
        if self.tax_type == "Lũy tiến từng phần":
            existing = frappe.db.sql(
                """
                SELECT name FROM `tabPersonal Income Tax`
                WHERE year = %s
                AND tax_type = 'Lũy tiến từng phần'
                AND name != %s
                AND (
                    (%s BETWEEN min_income AND max_income)
                    OR (%s BETWEEN min_income AND max_income)
                    OR (min_income BETWEEN %s AND %s)
                )
                """,
                (self.year, self.name or "", self.min_income, self.max_income, self.min_income, self.max_income)
            )
            if existing:
                frappe.throw(f"Khoảng thu nhập {self.min_income} - {self.max_income} đã tồn tại trong biểu thuế năm {self.year}")
