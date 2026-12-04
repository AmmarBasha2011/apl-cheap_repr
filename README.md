# مكتبة cheap_repr للغة APL

مكتبة cheap_repr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cheap_repr`.

## التثبيت

```
عمار مكتبة تحميل cheap_repr
```

أو من داخل مشروعك:

```apl
استورد cheap_repr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cheap_repr`، فلازم تكون متسطبة:

```
pip install cheap_repr
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 48، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشيب_ريبر_باسيك_ريبر` | `cheap_repr.basic_repr` | دالة |
| `تشيب_ريبر_تري_ريجيستير_ريبر` | `cheap_repr.try_register_repr` | دالة |
| `تشيب_ريبر_تشيب_ريبر` | `cheap_repr.cheap_repr` | دالة |
| `تشيب_ريبر_جد_ريبر_فونكتيون` | `cheap_repr.find_repr_function` | دالة |
| `تشيب_ريبر_ريبر_اري` | `cheap_repr.repr_array` | دالة |
| `تشيب_ريبر_ريبر_بانداس_سيريس` | `cheap_repr.repr_pandas_Series` | دالة |
| `تشيب_ريبر_ريبر_بانداس_فهرس` | `cheap_repr.repr_pandas_Index` | دالة |
| `تشيب_ريبر_ريبر_بانداس_كاتيجوريكال_فهرس` | `cheap_repr.repr_pandas_CategoricalIndex` | دالة |
| `تشيب_ريبر_ريبر_بانداس_مدى_فهرس` | `cheap_repr.repr_pandas_RangeIndex` | دالة |
| `تشيب_ريبر_ريبر_بانداس_مولتي_فهرس` | `cheap_repr.repr_pandas_MultiIndex` | دالة |
| `تشيب_ريبر_ريبر_بانداس_ينتيرفال_فهرس` | `cheap_repr.repr_pandas_IntervalIndex` | دالة |
| `تشيب_ريبر_ريبر_باوند_ميثود` | `cheap_repr.repr_bound_method` | دالة |
| `تشيب_ريبر_ريبر_بايتات` | `cheap_repr.repr_bytes` | دالة |
| `تشيب_ريبر_ريبر_برينتير` | `cheap_repr.repr_Printer` | دالة |
| `تشيب_ريبر_ريبر_بيانات_فرام` | `cheap_repr.repr_DataFrame` | دالة |
| `تشيب_ريبر_ريبر_ديفاولتديكت` | `cheap_repr.repr_defaultdict` | دالة |
| `تشيب_ريبر_ريبر_ديكوي` | `cheap_repr.repr_deque` | دالة |
| `تشيب_ريبر_ريبر_سلسلة_طبّق` | `cheap_repr.repr_ChainMap` | دالة |
| `تشيب_ريبر_ريبر_سوبريسيد_وارنينج` | `cheap_repr.ReprSuppressedWarning` | دالة |
| `تشيب_ريبر_ريبر_صحيح` | `cheap_repr.repr_int` | دالة |
| `تشيب_ريبر_ريبر_صف` | `cheap_repr.repr_tuple` | دالة |
| `تشيب_ريبر_ريبر_ضبط` | `cheap_repr.repr_Set` | دالة |
| `تشيب_ريبر_ريبر_ضبط_2` | `cheap_repr.repr_set` | دالة |
| `تشيب_ريبر_ريبر_فروزينسيت` | `cheap_repr.repr_frozenset` | دالة |
| `تشيب_ريبر_ريبر_قائمة` | `cheap_repr.repr_list` | دالة |
| `تشيب_ريبر_ريبر_قاموس` | `cheap_repr.repr_dict` | دالة |
| `تشيب_ريبر_ريبر_قاموس_عناصر` | `cheap_repr.repr_dict_items` | دالة |
| `تشيب_ريبر_ريبر_قاموس_قيم` | `cheap_repr.repr_dict_values` | دالة |
| `تشيب_ريبر_ريبر_قاموس_مفاتيح` | `cheap_repr.repr_dict_keys` | دالة |
| `تشيب_ريبر_ريبر_كاونتير` | `cheap_repr.repr_Counter` | دالة |
| `تشيب_ريبر_ريبر_كويري_ضبط` | `cheap_repr.repr_QuerySet` | دالة |
| `تشيب_ريبر_ريبر_مابينج` | `cheap_repr.repr_Mapping` | دالة |
| `تشيب_ريبر_ريبر_نداري` | `cheap_repr.repr_ndarray` | دالة |
| `تشيب_ريبر_ريبر_نص` | `cheap_repr.repr_str` | دالة |
| `تشيب_ريبر_ريبر_هيلبير` | `cheap_repr.ReprHelper` | دالة |
| `تشيب_ريبر_ريبر_هيلبير_ترونكات` | `cheap_repr.ReprHelper.truncate` | دالة |
| `تشيب_ريبر_ريبر_هيلبير_ريبر_يتيرابل` | `cheap_repr.ReprHelper.repr_iterable` | دالة |
| `تشيب_ريبر_ريبر_وبجيكت` | `cheap_repr.repr_object` | دالة |
| `تشيب_ريبر_ريبر_ورديريد_قاموس` | `cheap_repr.repr_OrderedDict` | دالة |
| `تشيب_ريبر_ريجيستير_ريبر` | `cheap_repr.register_repr` | دالة |
| `تشيب_ريبر_ريس_يكسيبتيونس_فروم_افتراضي_ريبر` | `cheap_repr.raise_exceptions_from_default_repr` | دالة |
| `تشيب_ريبر_ماكسبارتس` | `cheap_repr.maxparts` | دالة |
| `تشيب_ريبر_نورمال_ريبر` | `cheap_repr.normal_repr` | دالة |
| `تشيب_ريبر_وتيلس_استثناء_نص` | `cheap_repr.utils.exception_string` | دالة |
| `تشيب_ريبر_وتيلس_ساف_كوالنام` | `cheap_repr.utils.safe_qualname` | دالة |
| `تشيب_ريبر_وتيلس_فيويتيمس` | `cheap_repr.utils.viewitems` | دالة |
| `تشيب_ريبر_وتيلس_كوالنام` | `cheap_repr.utils.qualname` | دالة |
| `تشيب_ريبر_وتيلس_نوع_اسم` | `cheap_repr.utils.type_name` | دالة |
| `تشيب_ريبر_PY2` | `cheap_repr.PY2` | ثابت |
| `تشيب_ريبر_PY3` | `cheap_repr.PY3` | ثابت |
| `تشيب_ريبر_وتيلس_PY2` | `cheap_repr.utils.PY2` | ثابت |
| `تشيب_ريبر_وتيلس_PY3` | `cheap_repr.utils.PY3` | ثابت |
