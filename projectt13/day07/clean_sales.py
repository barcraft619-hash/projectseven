
import pandas as pd
import json
from pathlib import Path

src = Path('data/sales_corrupted.csv')
out = Path('data/clean')
out.mkdir(parents=True, exist_ok=True)

raw = pd.read_csv(src, dtype='string')
raw.columns = raw.columns.str.strip().str.lower()

# Сохраняем исходный порядок строк
raw['_row_id'] = range(len(raw))

# Очистка текста
for col in raw.select_dtypes('string').columns:
    raw[col] = raw[col].str.strip()

raw['status'] = raw['status'].str.lower()

# Преобразование чисел
raw['sale_id'] = pd.to_numeric(raw['sale_id'], errors='coerce')
raw['quantity'] = pd.to_numeric(raw['quantity'], errors='coerce')
raw['price'] = pd.to_numeric(
    raw['price'].str.replace(',', '.', regex=False),
    errors='coerce'
)
raw['date'] = pd.to_datetime(raw['date'], errors='coerce')

# Отдельные причины ошибок
reasons = pd.DataFrame(index=raw.index)

reasons['missing_sale_id'] = raw.sale_id.isna()
reasons['invalid_date'] = raw.date.isna()
reasons['invalid_quantity'] = (
    raw.quantity.isna() | raw.quantity.le(0)
)
reasons['invalid_price'] = (
    raw.price.isna() | raw.price.lt(0)
)
reasons['invalid_status'] = ~raw.status.isin(
    ['paid', 'returned', 'cancelled']
)

# Строки с ошибками
bad = reasons.any(axis=1)

# Карантин
quarantine = raw.loc[bad].copy()

quarantine['reason'] = reasons.loc[bad].apply(
    lambda row: ', '.join(row.index[row.values]),
    axis=1
)

# Оставляем только строки без ошибок
candidates = raw.loc[~bad].copy()

# Дубли определяются по sale_id
duplicate_mask = candidates.duplicated(
    'sale_id', keep='first'
)

duplicates = candidates.loc[duplicate_mask].copy()
clean = candidates.loc[~duplicate_mask].copy()

# Удаляем служебный столбец
clean = clean.drop(columns=['_row_id'])
duplicates = duplicates.drop(columns=['_row_id'])
quarantine = quarantine.drop(columns=['_row_id'])

# Сохраняем результаты
clean.to_csv(out / 'sales.csv', index=False)
duplicates.to_csv(out / 'duplicates.csv', index=False)
quarantine.to_csv(out / 'quarantine.csv', index=False)

# Отчёт
report = {
    'input': len(raw),
    'clean': len(clean),
    'duplicates': len(duplicates),
    'quarantine': len(quarantine),
    'reasons': {
        key: int(value.sum())
        for key, value in reasons.items()
    }
}

assert report['input'] == (
    report['clean'] +
    report['duplicates'] +
    report['quarantine']
)

with open(out / 'report.json', 'w', encoding='utf-8') as f:
    json.dump(report, f, ensure_ascii=False, indent=4)

print(json.dumps(report, ensure_ascii=False, indent=4))
