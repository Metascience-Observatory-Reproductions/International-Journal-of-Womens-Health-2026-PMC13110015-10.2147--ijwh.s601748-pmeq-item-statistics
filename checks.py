"""Consistency checks on PMC13110015 that need no random-number generator.

Reads table2_item_statistics.csv (Table 2) and supplementary_table_s1.csv (Supplementary
Table S1, CFA loadings, from the publisher's supplementary file) and compares them with the
article's text, Table 1 and Table 4. Every number printed here is quoted in README.md.
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
t2 = list(csv.DictReader(open(HERE / 'table2_item_statistics.csv', encoding='utf-8')))
s1 = list(csv.DictReader(open(HERE / 'supplementary_table_s1.csv', encoding='utf-8')))
col = {c: np.array([float(r[c]) for r in t2]) for c in ['Mean', 'SD', 'Skewness', 'Kurtosis', 'Factor Loading']}
cfa = np.array([float(r['Standardized Loading']) for r in s1])
factor = [r['Factor'] for r in s1]
assert [r['Item'] for r in s1] == [r['Item'] for r in t2]


def rng(x):
    return f'{x.min():.2f} to {x.max():.2f}'


print('1. Ranges stated in the text vs Table 2 (and the uniform bounds in replay.py)')
print(f"   Mean: text 'ranged from 3.31 to 4.17'; Table 2 {rng(col['Mean'])}; replay bounds 3.30-4.20")
print(f"   SD: text 'between 0.49 and 0.93'; Table 2 {rng(col['SD'])}; replay bounds 0.49-0.93")
print(f"   EFA loading: text 'between 0.42 and 0.83'; Table 2 {rng(col['Factor Loading'])}; replay bounds 0.42-0.83")
print(f"   values 0.49 / 0.93 in Table 2 SD column: {int((col['SD'] == 0.49).sum())} / {int((col['SD'] == 0.93).sum())}")
print(f"   values 0.42 / 0.83 in Table 2 Factor Loading column: "
      f"{int((col['Factor Loading'] == 0.42).sum())} / {int((col['Factor Loading'] == 0.83).sum())}")

print('\n2. Table 4 "Factor Loading Range" vs Table 2 loadings, items grouped as in Supplementary Table S1')
table4 = {'Physical and Emotional Impact': '0.51-0.83', 'Maternal Role Competence': '0.52-0.78',
          'Social Support and Stigma': '0.42-0.76', 'Access to Care': '0.42-0.74'}
for f, stated in table4.items():
    idx = [i for i, g in enumerate(factor) if g == f]
    efa = col['Factor Loading'][idx]
    print(f'   {f} (items {idx[0] + 1}-{idx[-1] + 1}): Table 4 {stated}; '
          f'Table 2 {efa.min():.2f}-{efa.max():.2f}; S1 (CFA) {cfa[idx].min():.2f}-{cfa[idx].max():.2f}')

print('\n3. Supplementary Table S1 (CFA standardized loadings)')
print(f"   range {rng(cfa)} (text: 'ranged between 0.52 and 0.84')")
d = np.round(cfa - col['Factor Loading'], 2)
print(f'   CFA minus EFA (Table 2) loading: {d.min():.2f} to {d.max():.2f}; negative in {int((d < 0).sum())} of 31 items')
print(f"   Pearson r(CFA loading, EFA loading) = {np.corrcoef(cfa, col['Factor Loading'])[0, 1]:.3f}")

print('\n4. Factor Loading vs Mean in Table 2')
r = np.corrcoef(col['Mean'], col['Factor Loading'])[0, 1]
print(f'   Pearson r(Mean, Factor Loading) = {r:.4f}')
lin = 0.42 + 0.41 * (col['Mean'] - 3.3) / 0.9
res = col['Factor Loading'] - lin
print(f'   Factor Loading - (0.42 + 0.41*(Mean-3.3)/0.9), printed Mean: {res.min():+.4f} to {res.max():+.4f}')
pairs = [(i, j)  # items with equal Mean are skipped
          for i in range(31) for j in range(31) if col['Mean'][i] < col['Mean'][j]]
viol = sum(col['Factor Loading'][i] > col['Factor Loading'][j] for i, j in pairs)
print(f'   item pairs where the higher Mean has the lower loading: {viol} of {len(pairs)}')

print('\n5. Skewness and kurtosis')
print(f"   Skewness {rng(col['Skewness'])}; negative in {int((col['Skewness'] < 0).sum())} of 31 items")
print(f"   Kurtosis {rng(col['Kurtosis'])}; negative in {int((col['Kurtosis'] < 0).sum())} of 31 items")
print(f"   all |skewness| and |kurtosis| <= 1: {bool((np.abs(col['Skewness']) <= 1).all() and (np.abs(col['Kurtosis']) <= 1).all())}")

print('\n6. Printed format')
for c in col:
    one = [r['Item'] for r in t2 if len(r[c].split('.')[1]) == 1]
    print(f"   {c}: {31 - len(one)} cells with two decimals" + (f"; one decimal in {', '.join(one)}" if one else ''))

print('\n7. Table 1 percentages vs n = 160')
for label, k, pct in [('Married', 109, '68.1'), ('Education >= Secondary', 95, '59.4'),
                      ('Spinal Cord Injury', 49, '30.6'), ('Multiple Sclerosis', 41, '25.6'),
                      ('Rheumatic Diseases', 37, '23.1'), ('Mobility Aid', 160, '100'),
                      ('Prenatal Care', 142, '88.7')]:
    print(f'   {label}: {k}/160 = {100 * k / 160:.3f}% (printed {pct}%)')

print('\n8. Table 4 variance explained')
v = [22.4, 17.1, 13.2, 11.4]
print(f"   {' + '.join(map(str, v))} = {sum(v):.1f} (text: '64.1% of the total variance')")
