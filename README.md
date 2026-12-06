# مكتبة datetype للغة APL

مكتبة datetype للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datetype`.

## التثبيت

```
عمار مكتبة تحميل datetype
```

أو من داخل مشروعك:

```apl
استورد datetype
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datetype`، فلازم تكون متسطبة:

```
pip install datetype
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 53، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتيتيب_اوار` | `datetype.aware` | دالة |
| `داتيتيب_اوار_تاريخ_وقت` | `datetype.AwareDateTime` | دالة |
| `داتيتيب_اوار_وقت` | `datetype.AwareTime` | دالة |
| `داتيتيب_تاريخ` | `datetype.Date` | دالة |
| `داتيتيب_تاريخ_تودي` | `datetype.Date.today` | دالة |
| `داتيتيب_تاريخ_توردينال` | `datetype.Date.toordinal` | دالة |
| `داتيتيب_تاريخ_تيميتوبل` | `datetype.Date.timetuple` | دالة |
| `داتيتيب_تاريخ_ريبلاك` | `datetype.Date.replace` | دالة |
| `داتيتيب_تاريخ_سترفتيم` | `datetype.Date.strftime` | دالة |
| `داتيتيب_تاريخ_فرومتيميستامب` | `datetype.Date.fromtimestamp` | دالة |
| `داتيتيب_تاريخ_فروموردينال` | `datetype.Date.fromordinal` | دالة |
| `داتيتيب_تاريخ_فروميسوفورمات` | `datetype.Date.fromisoformat` | دالة |
| `داتيتيب_تاريخ_فروميسوكاليندار` | `datetype.Date.fromisocalendar` | دالة |
| `داتيتيب_تاريخ_فقط` | `datetype.date_only` | دالة |
| `داتيتيب_تاريخ_كتيم` | `datetype.Date.ctime` | دالة |
| `داتيتيب_تاريخ_ووقت` | `datetype.DateTime` | دالة |
| `داتيتيب_تاريخ_ووقت_استيميزون` | `datetype.DateTime.astimezone` | دالة |
| `داتيتيب_تاريخ_ووقت_تاريخ` | `datetype.DateTime.date` | دالة |
| `داتيتيب_تاريخ_ووقت_تزنام` | `datetype.DateTime.tzname` | دالة |
| `داتيتيب_تاريخ_ووقت_تيميتز` | `datetype.DateTime.timetz` | دالة |
| `داتيتيب_تاريخ_ووقت_تيميستامب` | `datetype.DateTime.timestamp` | دالة |
| `داتيتيب_تاريخ_ووقت_دست` | `datetype.DateTime.dst` | دالة |
| `داتيتيب_تاريخ_ووقت_ريبلاك` | `datetype.DateTime.replace` | دالة |
| `داتيتيب_تاريخ_ووقت_سترفتيم` | `datetype.DateTime.strftime` | دالة |
| `داتيتيب_تاريخ_ووقت_فرومتيميستامب` | `datetype.DateTime.fromtimestamp` | دالة |
| `داتيتيب_تاريخ_ووقت_كتيم` | `datetype.DateTime.ctime` | دالة |
| `داتيتيب_تاريخ_ووقت_كومبين` | `datetype.DateTime.combine` | دالة |
| `داتيتيب_تاريخ_ووقت_نو` | `datetype.DateTime.now` | دالة |
| `داتيتيب_تاريخ_ووقت_وتكتيميتوبل` | `datetype.DateTime.utctimetuple` | دالة |
| `داتيتيب_تاريخ_ووقت_وتكفرومتيميستامب` | `datetype.DateTime.utcfromtimestamp` | دالة |
| `داتيتيب_تاريخ_ووقت_وتكنو` | `datetype.DateTime.utcnow` | دالة |
| `داتيتيب_تاريخ_ووقت_وتكوفسيت` | `datetype.DateTime.utcoffset` | دالة |
| `داتيتيب_تاريخ_ووقت_وقت` | `datetype.DateTime.time` | دالة |
| `داتيتيب_تاريخ_ووقت_يسوفورمات` | `datetype.DateTime.isoformat` | دالة |
| `داتيتيب_تاريخ_ووقت_يسوكاليندار` | `datetype.DateTime.isocalendar` | دالة |
| `داتيتيب_تاريخ_ويكدي` | `datetype.Date.weekday` | دالة |
| `داتيتيب_تاريخ_يسوفورمات` | `datetype.Date.isoformat` | دالة |
| `داتيتيب_تاريخ_يسوكاليندار` | `datetype.Date.isocalendar` | دالة |
| `داتيتيب_تاريخ_يسويكدي` | `datetype.Date.isoweekday` | دالة |
| `داتيتيب_ستربتيم` | `datetype.strptime` | دالة |
| `داتيتيب_فروميسوفورمات` | `datetype.fromisoformat` | دالة |
| `داتيتيب_كونكريت` | `datetype.concrete` | دالة |
| `داتيتيب_نيف` | `datetype.naive` | دالة |
| `داتيتيب_نيف_تاريخ_وقت` | `datetype.NaiveDateTime` | دالة |
| `داتيتيب_نيف_وقت` | `datetype.NaiveTime` | دالة |
| `داتيتيب_وقت` | `datetype.Time` | دالة |
| `داتيتيب_وقت_تزنام` | `datetype.Time.tzname` | دالة |
| `داتيتيب_وقت_دست` | `datetype.Time.dst` | دالة |
| `داتيتيب_وقت_ريبلاك` | `datetype.Time.replace` | دالة |
| `داتيتيب_وقت_سترفتيم` | `datetype.Time.strftime` | دالة |
| `داتيتيب_وقت_فروميسوفورمات` | `datetype.Time.fromisoformat` | دالة |
| `داتيتيب_وقت_وتكوفسيت` | `datetype.Time.utcoffset` | دالة |
| `داتيتيب_وقت_يسوفورمات` | `datetype.Time.isoformat` | دالة |
| `داتيتيب_TYPE_تشيكينج` | `datetype.TYPE_CHECKING` | ثابت |
