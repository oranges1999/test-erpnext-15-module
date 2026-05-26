# Copyright (c) 2024, Your Company and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class InsuranceRate(Document):
    def validate(self):
        self.validate_rates()

    def validate_rates(self):
        if self.social_insurance_rate and self.social_insurance_rate > 100:
            frappe.throw("Tỷ lệ BHXH không thể lớn hơn 100%")
        if self.health_insurance_rate and self.health_insurance_rate > 100:
            frappe.throw("Tỷ lệ BHYT không thể lớn hơn 100%")
        if self.unemployment_insurance_rate and self.unemployment_insurance_rate > 100:
            frappe.throw("Tỷ lệ BHTN không thể lớn hơn 100%")
