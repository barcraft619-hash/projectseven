
import numpy as np
import pandas as pd
from pathlib import Path

SEED = 1234  # Замени на seed из Дня 6
rng = np.random.default_rng(SEED)

n = 100_000
number_orders = 65000

order_ids = rng.integers(1, number_orders + 1, n)

customers = rng.integers(1, 12001, number_orders)
dates = rng.integers(0, 365, number_orders)

categories = ['Электроника', 'Книги', 'Дом', 'Спорт']

df = pd.DataFrame({
    'sale_id': np.arange(1, n + 1),
    'order_id': order_ids,
    'customer_id': customers[order_ids - 1],
    'date': pd.Timestamp('2025-01-01') +
            pd.to_timedelta(dates[order_ids - 1], unit='D'),
    'product_id': rng.integers(1, 501, n),
    'category': rng.choice(categories, n),
    'quantity': rng.integers(1, 6, n),
    'price': rng.integers(500, 60001, n),
    'status': rng.choice(
        ['paid', 'returned', 'cancelled'],
        n,
        p=[0.90, 0.06, 0.04]
    )
})

Path('data').mkdir(exist_ok=True)
df.to_csv('data/sales_100k.csv', index=False)

print('Успешно создано:', len(df), 'строк')
print('Заказов:', df.order_id.nunique())
print('Клиентов:', df.customer_id.nunique())
