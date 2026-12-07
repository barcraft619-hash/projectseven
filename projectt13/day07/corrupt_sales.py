
import pandas as pd
import numpy as np
from pathlib import Path

SEED = 1234
rng = np.random.default_rng(SEED)

source = Path('../data/sales_100k.csv')
output = Path('data')
output.mkdir(exist_ok=True)

df = pd.read_csv(source, dtype='string')

n = len(df)
count = int(n * 0.025)

# Разные типы повреждений
groups = np.array_split(
    rng.permutation(n)[:count], 5
)

# Пустая цена
df.loc[groups[0], 'price'] = ''

# Неверная дата
df.loc[groups[1], 'date'] = 'неверная дата'

# Отрицательная цена
df.loc[groups[2], 'price'] = '-500'

# Неизвестный статус
df.loc[groups[3], 'status'] = 'unknown'

# Пустое количество
df.loc[groups[4], 'quantity'] = ''

# Добавляем дубли
duplicates = df.sample(
    n=500,
    random_state=SEED
)

df = pd.concat([df, duplicates], ignore_index=True)

df.to_csv(
    output / 'sales_corrupted.csv',
    index=False
)

print('Повреждённых данных создано!')
print('Исходных строк:', n)
print('Строк после добавления дублей:', len(df))
