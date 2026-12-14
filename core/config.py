# الإعدادات العامة للنظام
import os

PROJECT_NAME = "FreshSupply Core"
STUDENT_NAME = "أحمد صالح المسلم"
TRAINING_NUMBER = "446127074"
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./fresh_supply.db")
# عدد الأيام التي يُعتبر المنتج خلالها قريباً من الانتهاء في تقرير التلف
EXPIRY_WARNING_DAYS = 3
# الأدوار المسموحة في النظام (RBAC)
ALLOWED_ROLES = ("admin", "manager", "worker")
