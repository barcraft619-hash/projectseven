
import pandas as pd
from pathlib import Path

file = Path('data/clean/sales.csv')

df = pd.read_csv(file)

# Уникальность sale_id
assert df['sale_id'].is_unique

# Цена неотрицательная
assert (df['price'] >= 0).all()

# Количество положительное
assert (df['quantity'] > 0).all()

# Нет пропусков
assert df.isna().sum().sum() == 0

print('Все тесты пройдены успешно!')
