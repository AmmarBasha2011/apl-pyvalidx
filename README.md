Last updated: 2026-12-08

# مكتبة pyvalidx للغة APL

مكتبة pyvalidx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyvalidx`.

## التثبيت

```
عمار مكتبة تحميل pyvalidx
```

أو من داخل مشروعك:

```apl
استورد pyvalidx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyvalidx`، فلازم تكون متسطبة:

```
pip install pyvalidx
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 33، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفاليدكس_أنواع_هل_بولين` | `pyvalidx.types.is_boolean` | دالة |
| `بيفاليدكس_أنواع_هل_قائمة` | `pyvalidx.types.is_list` | دالة |
| `بيفاليدكس_أنواع_هل_قاموس` | `pyvalidx.types.is_dict` | دالة |
| `بيفاليدكس_أنواع_هل_ين` | `pyvalidx.types.is_in` | دالة |
| `بيفاليدكس_استثناء_فاليداتيون_استثناء` | `pyvalidx.exception.ValidationException` | دالة |
| `بيفاليدكس_استثناء_فاليداتيون_استثناء_إلى_جسون` | `pyvalidx.exception.ValidationException.to_json` | دالة |
| `بيفاليدكس_استثناء_فاليداتيون_استثناء_إلى_قاموس` | `pyvalidx.exception.ValidationException.to_dict` | دالة |
| `بيفاليدكس_تاريخ_هل_باست_تاريخ` | `pyvalidx.date.is_past_date` | دالة |
| `بيفاليدكس_تاريخ_هل_تاريخ` | `pyvalidx.date.is_date` | دالة |
| `بيفاليدكس_تاريخ_هل_تودي` | `pyvalidx.date.is_today` | دالة |
| `بيفاليدكس_تاريخ_هل_فوتور_تاريخ` | `pyvalidx.date.is_future_date` | دالة |
| `بيفاليدكس_فيلدس_فيلد_فاليداتيد` | `pyvalidx.fields.field_validated` | دالة |
| `بيفاليدكس_كور_أدنى_طول` | `pyvalidx.core.min_length` | دالة |
| `بيفاليدكس_كور_أقصى_طول` | `pyvalidx.core.max_length` | دالة |
| `بيفاليدكس_كور_ريكويريد_يف` | `pyvalidx.core.required_if` | دالة |
| `بيفاليدكس_كور_سام_اس` | `pyvalidx.core.same_as` | دالة |
| `بيفاليدكس_كور_كوستوم` | `pyvalidx.core.custom` | دالة |
| `بيفاليدكس_كور_هل_ريكويريد` | `pyvalidx.core.is_required` | دالة |
| `بيفاليدكس_كور_هل_نوت_يمبتي` | `pyvalidx.core.is_not_empty` | دالة |
| `بيفاليدكس_موديل_فاليداتيد_موديل` | `pyvalidx.model.ValidatedModel` | دالة |
| `بيفاليدكس_موديل_فاليداتيد_موديل_فاليدات` | `pyvalidx.model.ValidatedModel.validate` | دالة |
| `بيفاليدكس_موديل_فاليداتيد_موديل_فاليدات_بيانات` | `pyvalidx.model.ValidatedModel.validate_data` | دالة |
| `بيفاليدكس_نص_مطابقات_ريجيكس` | `pyvalidx.string.matches_regex` | دالة |
| `بيفاليدكس_نص_نو_وهيتيسباك` | `pyvalidx.string.no_whitespace` | دالة |
| `بيفاليدكس_نص_هل_سترونج_باسورد` | `pyvalidx.string.is_strong_password` | دالة |
| `بيفاليدكس_نص_هل_فون` | `pyvalidx.string.is_phone` | دالة |
| `بيفاليدكس_نص_هل_يميل` | `pyvalidx.string.is_email` | دالة |
| `بيفاليدكس_نص_يملك_نو_كومون_باسورد` | `pyvalidx.string.has_no_common_password` | دالة |
| `بيفاليدكس_نوميريك_أدنى_قيمة` | `pyvalidx.numeric.min_value` | دالة |
| `بيفاليدكس_نوميريك_أقصى_قيمة` | `pyvalidx.numeric.max_value` | دالة |
| `بيفاليدكس_نوميريك_هل_بوسيتيف` | `pyvalidx.numeric.is_positive` | دالة |
| `بيفاليدكس_نوميريك_هل_عشري` | `pyvalidx.numeric.is_float` | دالة |
| `بيفاليدكس_نوميريك_هل_ينتيجير` | `pyvalidx.numeric.is_integer` | دالة |
