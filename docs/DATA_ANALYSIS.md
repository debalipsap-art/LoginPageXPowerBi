# Sample data and calculations

The reviewed [CSV](../data/superstore.csv) has 9,994 rows, 15 columns and no missing cells detected by the current Pandas load. Multiple rows can share an Order ID. Counting rows as orders would overstate volume.

## Metric dictionary

| JSON fields | Calculation after filtering |
|---|---|
| `sales`, `profit`, `quantity` | Sums of Sales, Profit and Quantity |
| `orders`, `customers` | Distinct Order ID and Customer ID counts |
| `margin`, `aov` | Profit divided by sales and sales divided by orders respectively. Zero for a zero denominator. |
| `days`, `discount` | Row means of Days and Discount, zero for empty selection |
| `months` | Sales grouped by Month, January to December, missing months zero-filled |
| `categories`, `regions`, `segments`, `shipping` | Sales grouped by Category, Region, Segment and Ship Mode |
| `products`, `sub`, `subprofit` | Top ten Product Name sales, Sub-Category sales and Sub-Category profit |

`metrics()` validates nonempty Year, Region and Category values against the full dataset before intersecting them. `group()` sorts descending and rounds grouped amounts to four decimals. With all years selected, each month combines years. Average order value in a filtered view includes only selected lines.

## Reproduce reference values

```powershell
python -c "from analytics_summit import metrics; print([(m['orders'],round(m['sales'],2),round(m['profit'],2)) for m in (metrics(),metrics('2017','South','Furniture'))])"
```

| Selection | Orders | Customers | Sales | Profit | Margin |
|---|---:|---:|---:|---:|---:|
| All | 5,009 | 793 | 2,297,200.86 | 286,397.02 | 12.47% |
| 2017 South Furniture | 89 | 82 | 38,305.43 | -584.40 | -1.53% |

The UI formats amounts with ₹ and Indian digit grouping. The code does no currency conversion. Source currency, licensing and business provenance require separate verification. Treat these as demonstration figures.

[Dashboard](DASHBOARD.md) · [API](API_DOCUMENTATION.md)

[Documentation index](INDEX.md)
