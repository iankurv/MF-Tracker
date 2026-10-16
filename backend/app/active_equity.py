import re

CATEGORIES = (
    ('Large & Mid Cap Fund',('large & mid cap','large and mid cap')),
    ('Small Cap Fund',('small cap',)),
    ('Mid Cap Fund',('mid cap',)),
    ('Large Cap Fund',('large cap',)),
    ('Flexi Cap Fund',('flexi cap',)),
    ('Multi Cap Fund',('multi cap',)),
    ('Focused Fund',('focused fund',)),
    ('Value Fund',('value fund',)),
    ('Contra Fund',('contra fund',)),
    ('Dividend Yield Fund',('dividend yield',)),
    ('ELSS',('elss','tax saver')),
    ('Sectoral/Thematic',('sectoral','thematic')),
)

def canonical_category(category):
    text=(category or '').lower()
    if 'open ended' not in text or 'index fund' in text or 'exchange traded' in text: return None
    return next((name for name,patterns in CATEGORIES if any(pattern in text for pattern in patterns)),None)

def canonical_plan(plan,name=''):
    text=((plan or '')+' '+(name or '')).lower()
    if 'direct' in text: return 'Direct'
    if 'regular' in text: return 'Regular'
    return None

def is_growth(option):
    # AMCs also label the reinvestment option Cumulative; IDCW still needs distributions.
    text=(option or '').lower()
    return bool(re.search(r'\b(?:growth|cumulative)\b',text) and not re.search(r'\b(?:idcw|dividend)\b',text))

def is_active_equity(fund):
    return fund.segment=='Equity' and canonical_category(fund.category) is not None and canonical_plan(fund.plan,fund.name) is not None and is_growth(fund.option)

def category_key(category):
    match=re.search(r'\((.*)\)\s*$',category or '')
    return match.group(1).strip() if match else ''

def normalized(value): return re.sub(r'[^a-z0-9]','',(value or '').lower())

def category_label(value):
    if canonical:=canonical_category(value): return canonical
    value=value or ''
    inner=value[value.find('(')+1:value.rfind(')')] if '(' in value and ')' in value else value
    return inner.rsplit(' - ',1)[-1].strip()
