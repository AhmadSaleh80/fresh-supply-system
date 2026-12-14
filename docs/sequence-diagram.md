# المخطط التسلسلي Sequence Diagram — FreshSupply Core

**إعداد الطالب:** أحمد صالح المسلم — **الرقم التدريبي:** 446127074

> النسخة المصممة PDF من هذا المخطط موجودة في نفس المجلد باسم
> `sequence-diagram.pdf`.

يغطي المخطط الطبقات الأربع: العميل، طبقة API ‏(Routers)، طبقة منطق
الأعمال (Services)، وقاعدة البيانات، لسيناريو إنشاء شحنة وتتبعها.

```mermaid
sequenceDiagram
    participant Client as العميل
    participant API as API (Routers)
    participant Service as Service (منطق الأعمال)
    participant DB as قاعدة البيانات

    Client->>API: طلب إنشاء شحنة
    API->>Service: التحقق من المنتج والكمية
    Service->>DB: استعلام المخزون
    DB-->>Service: الكمية المتوفرة
    Service->>DB: خصم الكمية وحفظ الشحنة
    DB-->>Service: تم الحفظ
    Service-->>API: بيانات الشحنة
    API-->>Client: رد ناجح مع حالة الشحنة
    Client->>API: طلب تتبع الشحنة
    API-->>Client: الحالة الحالية للشحنة
```

ترتيب الرسائل: طلب إنشاء الشحنة، التحقق من المنتج والكمية، استعلام
المخزون، خصم الكمية والحفظ، ثم الرد الناجح، وبعدها طلب التتبع والرد
بالحالة الحالية.
