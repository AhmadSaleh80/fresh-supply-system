# FreshSupply Core — نظام إدارة وتتبع سلاسل الإمداد والتخزين الذكي للمنتجات الطازجة

**الطالب:** أحمد صالح المسلم
**الرقم التدريبي:** 446127074
**المقرر:** هندسة البرمجيات — مشروع تطبيقي

واجهة برمجية (Backend) بـ Python و FastAPI لإدارة مستودعات المنتجات الطازجة:
تسجيل المنتجات وتتبع تاريخ الصلاحية ودرجة حرارة الحفظ، التنبيه عند تجاوز
الحرارة المسموحة، إدارة الشحنات وتتبعها، صلاحيات المستخدمين (RBAC)،
وتقرير تلف تلقائي للمنتجات المنتهية أو القريبة من الانتهاء.

## التشغيل

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

ثم افتح صفحة التجربة Swagger UI على المسار `/docs`.

## الاختبارات

```bash
python -m pytest
```

## هيكل المشروع

- `core/` الإعدادات العامة وقاعدة البيانات
- `models/` نماذج قاعدة البيانات (ORM Models)
- `schemas/` التحقق من البيانات (Pydantic Schemas)
- `services/` منطق الأعمال (Business Logic & Workflow)
- `routers/` نقاط النهاية (API Endpoints)
- `tests/` اختبارات الوحدة والتكاملية
- `docs/` وثيقة المتطلبات SRS والمخطط التسلسلي

## أهم نقاط النهاية

| الطريقة | المسار | الوصف |
|---|---|---|
| POST | `/api/auth/register` | تسجيل مستخدم جديد مع الدور |
| POST | `/api/auth/login` | تسجيل الدخول |
| GET | `/api/auth/users` | قائمة المستخدمين (للمدير فقط) |
| POST | `/api/inventory/products` | تسجيل منتج جديد |
| GET | `/api/inventory/products` | قائمة المنتجات |
| POST | `/api/inventory/products/{id}/audit` | فحص درجة حرارة التخزين |
| GET | `/api/inventory/spoilage-report` | تقرير التلف التلقائي |
| POST | `/api/shipments/` | إنشاء شحنة |
| GET | `/api/shipments/{id}` | تتبع شحنة |
| PATCH | `/api/shipments/{id}/status` | تحديث حالة الشحنة |
