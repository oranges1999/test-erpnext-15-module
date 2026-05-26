from . import __version__ as app_version

app_name = "hr_custom_vn"
app_title = "HR Custom Vietnam"
app_publisher = "Your Company"
app_description = "Module tùy chỉnh HR cho Việt Nam - ngày lễ, bảo hiểm, thuế TNCN"
app_email = "info@yourcompany.com"
app_license = "MIT"

required_apps = ["erpnext"]

# DocType
doctype_js = {}
doctype_list_js = {}
doctype_tree_js = {}
doctype_calendar = {}

# Fixtures
fixtures = []

# Custom fields
custom_fields = {
    "Employee": [
        {
            "fieldname": "custom_tax_code",
            "fieldtype": "Data",
            "label": "Mã số thuế",
            "insert_after": "personal_email"
        },
        {
            "fieldname": "custom_bank_account",
            "fieldtype": "Data",
            "label": "Số tài khoản ngân hàng",
            "insert_after": "bank_name"
        }
    ],
    "Salary Slip": [
        {
            "fieldname": "custom_social_insurance",
            "fieldtype": "Currency",
            "label": "Bảo hiểm xã hội",
            "insert_after": "gross_pay"
        },
        {
            "fieldname": "custom_health_insurance",
            "fieldtype": "Currency",
            "label": "Bảo hiểm y tế",
            "insert_after": "custom_social_insurance"
        },
        {
            "fieldname": "custom_unemployment_insurance",
            "fieldtype": "Currency",
            "label": "Bảo hiểm thất nghiệp",
            "insert_after": "custom_health_insurance"
        },
        {
            "fieldname": "custom_personal_income_tax",
            "fieldtype": "Currency",
            "label": "Thuế TNCN",
            "insert_after": "custom_unemployment_insurance"
        },
        {
            "fieldname": "custom_net_pay_vn",
            "fieldtype": "Currency",
            "label": "Thực lãnh (VN)",
            "insert_after": "custom_personal_income_tax"
        }
    ]
}

# Scheduled tasks
scheduler_events = {
    "cron": {
        "0 0 1 1 *": [
            "hr_custom_vn.tasks.update_insurance_rates"
        ]
    }
}

# Permissions
permission_query_conditions = {}
has_permission = {}

# Override methods
override_whitelisted_methods = {}
