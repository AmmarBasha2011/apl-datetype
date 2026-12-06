"""مولّد تلقائياً — مكتبة datetype لـ APL.

مكتبة datetype للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datetype، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATETYPE_FUNCS = {
    "داتيتيب_اوار": "datetype.aware",
    "داتيتيب_اوار_تاريخ_وقت": "datetype.AwareDateTime",
    "داتيتيب_اوار_وقت": "datetype.AwareTime",
    "داتيتيب_تاريخ": "datetype.Date",
    "داتيتيب_تاريخ_تودي": "datetype.Date.today",
    "داتيتيب_تاريخ_توردينال": "datetype.Date.toordinal",
    "داتيتيب_تاريخ_تيميتوبل": "datetype.Date.timetuple",
    "داتيتيب_تاريخ_ريبلاك": "datetype.Date.replace",
    "داتيتيب_تاريخ_سترفتيم": "datetype.Date.strftime",
    "داتيتيب_تاريخ_فرومتيميستامب": "datetype.Date.fromtimestamp",
    "داتيتيب_تاريخ_فروموردينال": "datetype.Date.fromordinal",
    "داتيتيب_تاريخ_فروميسوفورمات": "datetype.Date.fromisoformat",
    "داتيتيب_تاريخ_فروميسوكاليندار": "datetype.Date.fromisocalendar",
    "داتيتيب_تاريخ_فقط": "datetype.date_only",
    "داتيتيب_تاريخ_كتيم": "datetype.Date.ctime",
    "داتيتيب_تاريخ_ووقت": "datetype.DateTime",
    "داتيتيب_تاريخ_ووقت_استيميزون": "datetype.DateTime.astimezone",
    "داتيتيب_تاريخ_ووقت_تاريخ": "datetype.DateTime.date",
    "داتيتيب_تاريخ_ووقت_تزنام": "datetype.DateTime.tzname",
    "داتيتيب_تاريخ_ووقت_تيميتز": "datetype.DateTime.timetz",
    "داتيتيب_تاريخ_ووقت_تيميستامب": "datetype.DateTime.timestamp",
    "داتيتيب_تاريخ_ووقت_دست": "datetype.DateTime.dst",
    "داتيتيب_تاريخ_ووقت_ريبلاك": "datetype.DateTime.replace",
    "داتيتيب_تاريخ_ووقت_سترفتيم": "datetype.DateTime.strftime",
    "داتيتيب_تاريخ_ووقت_فرومتيميستامب": "datetype.DateTime.fromtimestamp",
    "داتيتيب_تاريخ_ووقت_كتيم": "datetype.DateTime.ctime",
    "داتيتيب_تاريخ_ووقت_كومبين": "datetype.DateTime.combine",
    "داتيتيب_تاريخ_ووقت_نو": "datetype.DateTime.now",
    "داتيتيب_تاريخ_ووقت_وتكتيميتوبل": "datetype.DateTime.utctimetuple",
    "داتيتيب_تاريخ_ووقت_وتكفرومتيميستامب": "datetype.DateTime.utcfromtimestamp",
    "داتيتيب_تاريخ_ووقت_وتكنو": "datetype.DateTime.utcnow",
    "داتيتيب_تاريخ_ووقت_وتكوفسيت": "datetype.DateTime.utcoffset",
    "داتيتيب_تاريخ_ووقت_وقت": "datetype.DateTime.time",
    "داتيتيب_تاريخ_ووقت_يسوفورمات": "datetype.DateTime.isoformat",
    "داتيتيب_تاريخ_ووقت_يسوكاليندار": "datetype.DateTime.isocalendar",
    "داتيتيب_تاريخ_ويكدي": "datetype.Date.weekday",
    "داتيتيب_تاريخ_يسوفورمات": "datetype.Date.isoformat",
    "داتيتيب_تاريخ_يسوكاليندار": "datetype.Date.isocalendar",
    "داتيتيب_تاريخ_يسويكدي": "datetype.Date.isoweekday",
    "داتيتيب_ستربتيم": "datetype.strptime",
    "داتيتيب_فروميسوفورمات": "datetype.fromisoformat",
    "داتيتيب_كونكريت": "datetype.concrete",
    "داتيتيب_نيف": "datetype.naive",
    "داتيتيب_نيف_تاريخ_وقت": "datetype.NaiveDateTime",
    "داتيتيب_نيف_وقت": "datetype.NaiveTime",
    "داتيتيب_وقت": "datetype.Time",
    "داتيتيب_وقت_تزنام": "datetype.Time.tzname",
    "داتيتيب_وقت_دست": "datetype.Time.dst",
    "داتيتيب_وقت_ريبلاك": "datetype.Time.replace",
    "داتيتيب_وقت_سترفتيم": "datetype.Time.strftime",
    "داتيتيب_وقت_فروميسوفورمات": "datetype.Time.fromisoformat",
    "داتيتيب_وقت_وتكوفسيت": "datetype.Time.utcoffset",
    "داتيتيب_وقت_يسوفورمات": "datetype.Time.isoformat",
}

DATETYPE_CONSTS = {
    "داتيتيب_TYPE_تشيكينج": "datetype.TYPE_CHECKING",
}

IMPORT_MODULES = ['datetype']
IMPORT_CHECK = r"(?<![\w.])(?:datetype)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATETYPE_HELP = [
    "# datetype - مكتبة datetype للغة APL",
]

_DATETYPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datetype_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATETYPE_CONSTS:
        return DATETYPE_CONSTS[word]
    if word in DATETYPE_FUNCS:
        return DATETYPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATETYPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATETYPE_TOKEN.sub(_datetype_replace, text)
