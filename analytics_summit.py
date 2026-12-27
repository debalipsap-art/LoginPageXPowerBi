from pathlib import Path
from functools import lru_cache
import pandas as pd
from plotly.offline import get_plotlyjs

df = pd.read_csv(Path(__file__).parent / 'data' / 'superstore.csv')
report_script = lru_cache(maxsize=1)(get_plotlyjs)

@lru_cache(maxsize=100)
def metrics(year='', region='', category=''):
    d = df
    for key, value in [('Year', year), ('Region', region), ('Category', category)]:
        if value:
            if value not in set(df[key].astype(str)):
                raise ValueError(key)
            d = d[d[key].astype(str) == value]
    def group(column, measure='Sales', limit=None):
        totals = d.groupby(column)[measure].sum().sort_values(ascending=False)
        return [[n, round(float(v), 4)] for n,v in totals.head(limit or len(totals)).items()]
    sales, profit = float(d.Sales.sum()), float(d.Profit.sum())
    orders = int(d['Order ID'].nunique())
    return dict(sales=sales, profit=profit, orders=orders, margin=profit/sales if sales else 0,
                customers=int(d['Customer ID'].nunique()), quantity=int(d.Quantity.sum()),
                aov=sales/orders if orders else 0, days=float(d.Days.mean() or 0) if len(d) else 0,
                discount=float(d.Discount.mean()) if len(d) else 0,
                months=d.groupby('Month').Sales.sum().reindex(range(1,13),fill_value=0).tolist(),
                categories=group('Category'), regions=group('Region'), segments=group('Segment'),
                shipping=group('Ship Mode'), products=group('Product Name',limit=10),
                sub=group('Sub-Category'), subprofit=group('Sub-Category','Profit'))
