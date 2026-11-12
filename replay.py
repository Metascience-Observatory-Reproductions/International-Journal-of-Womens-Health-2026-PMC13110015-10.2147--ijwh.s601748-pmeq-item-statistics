"""Regenerate Table 2 ("Item Statistics and Factor Loadings") of PMC13110015 with NumPy.

One program: seed NumPy's legacy generator with 42, draw four blocks of 31 uniform numbers in
column order (Mean, SD, Skewness, Kurtosis), then reseed with 42 and draw 31 more for Factor
Loading (the same draws as Mean). Mean, SD, Skewness and Kurtosis are printed truncated to two
decimals (digits cut toward zero); Factor Loading is rounded to two decimals.

Compares every one of the 155 value cells with table2_item_statistics.csv, writes compare.csv
(published, generated = exact generator output, diff = published - generated) and exits non-zero
on any mismatch.
"""

import csv
import sys
from decimal import ROUND_DOWN, Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

np.random.seed(42)
mean = np.random.uniform(3.30, 4.20, 31)        # stream positions 0-30
sd = np.random.uniform(0.49, 0.93, 31)          # 31-61
skewness = np.random.uniform(-0.65, -0.10, 31)  # 62-92
kurtosis = np.random.uniform(-0.15, 0.92, 31)   # 93-123
np.random.seed(42)
loading = np.random.uniform(0.42, 0.83, 31)     # 0-30 again: the same draws as Mean

GEN = {'Mean': mean, 'SD': sd, 'Skewness': skewness, 'Kurtosis': kurtosis,
       'Factor Loading': loading}
RULE = {'Mean': 'trunc', 'SD': 'trunc', 'Skewness': 'trunc', 'Kurtosis': 'trunc',
        'Factor Loading': 'round'}


def printed(x, rule):
    """The generated value at the table's two decimals, as a Decimal."""
    d = Decimal(float(x))   # exact binary value
    if rule == 'trunc':
        return d.quantize(Decimal('0.01'), rounding=ROUND_DOWN)   # cut toward zero
    return Decimal(repr(round(float(x), 2)))                       # np.round / round(x, 2)


rows = list(csv.DictReader(open(HERE / 'table2_item_statistics.csv', encoding='utf-8')))
assert len(rows) == 31
out, ok, n, misses = [], {c: 0 for c in GEN}, 0, []
for i, r in enumerate(rows):
    rec = {'item': r['Item']}
    for col, g in GEN.items():
        pub = r[col]
        gen = float(g[i])
        d = float(Decimal(pub) - Decimal(gen))
        rec[f'{col}_published'] = pub
        rec[f'{col}_generated'] = repr(gen)
        rec[f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
        n += 1
        if printed(gen, RULE[col]) == Decimal(pub):
            ok[col] += 1
        else:
            misses.append((r['Item'], col, pub, gen))
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col in GEN:
    print(f'{col:15s} {ok[col]} of 31 cells reproduced ({RULE[col]} to 2 decimals)')
for m in misses:
    print('MISMATCH', *m)
# For information: how many cells the other printing rule would give.
other = {'trunc': 'round', 'round': 'trunc'}
print('\nwith the other rule:', '; '.join(
    f"{col} {sum(printed(g[i], other[RULE[col]]) == Decimal(rows[i][col]) for i in range(31))} of 31 "
    f"({other[RULE[col]]})" for col, g in GEN.items()))
total = sum(ok.values())
print(f'\n{total} of {n} Table 2 value cells reproduced.')
sys.exit(0 if total == n else 1)
