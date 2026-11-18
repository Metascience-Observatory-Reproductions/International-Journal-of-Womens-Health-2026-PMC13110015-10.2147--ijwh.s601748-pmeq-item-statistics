# Reproducing data in "Psychometric Validation of a Patient-Reported Measure of Pregnancy and Motherhood Experiences in Turkish Women with Physical Disabilities" with a random number generator

**Summary**

- All 155 value cells of Table 2 ("Item Statistics and Factor Loadings": Mean, SD, Skewness,
  Kurtosis and Factor Loading for 31 questionnaire items) are reproduced exactly by NumPy's
  legacy generator seeded with 42.
- The recipe is four `np.random.uniform` calls of 31 values each, one per column in table order,
  then a reseed with 42 and a fifth call for Factor Loading. Mean, SD, Skewness and Kurtosis are
  printed with their digits cut after two decimals; Factor Loading is rounded.
- The paper presents the table as item statistics computed from 160 participants' responses
  (analysed in "IBM SPSS Statistics version 26.0 and AMOS version 24.0"). It does not say that
  any value was simulated.
- The text gives the standard deviations as "between 0.49 and 0.93" and the EFA loadings as
  "between 0.42 and 0.83". The table's own ranges are 0.50–0.91 and 0.43–0.82; the quoted
  figures equal the bounds of the uniform draws that reproduce the columns.

## Paper

Mehmet ÇOPUROĞLU, Özge B A Y K A N ÇOPUROĞLU, Hanife ABAKAY, Ayşe GÜÇ. "Psychometric Validation
of a Patient-Reported Measure of Pregnancy and Motherhood Experiences in Turkish Women with
Physical Disabilities." *International Journal of Women's Health* 18 (2026), article 601748.
[doi:10.2147/IJWH.S601748](https://doi.org/10.2147/IJWH.S601748) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13110015). Received 6 Feb 2026, accepted
11 Apr 2026.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 2, "Item Statistics and Factor Loadings", lists for each of the 31 items of the Turkish
Pregnancy and Motherhood Evaluation Questionnaire (PMEQ) its Mean, SD, Skewness, Kurtosis and
Factor Loading. Its note reads: "Descriptive analysis (mean, SD, skewness, and kurtosis) for
item-level. Exploratory factor analysis (EFA) with varimax rotation for factor loadings."

What the paper says about these values:

- **Participants** (Methods). "The study sample consisted of 160 women aged between 18 and 50
  years, all of whom had a confirmed diagnosis of a chronic physical disability prior to
  pregnancy." Each item "is rated on a 5-point Likert scale" (Instrument).
- **Statistical Analysis** (Methods). "All statistical analyses were performed using IBM SPSS
  Statistics version 26.0 and AMOS version 24.0. Descriptive statistics, including means,
  standard deviations, skewness, and kurtosis values, were computed for all PMEQ items".
- **Results.** "Descriptive statistics and factor loadings for all 31 items of the Turkish PMEQ
  are presented in Table 2. Item means ranged from 3.31 to 4.17, with standard deviations
  between 0.49 and 0.93." And: "Exploratory factor analysis revealed item loadings between 0.42
  and 0.83 across the four underlying constructs".
- **Data Sharing Statement.** "The datasets generated and/or analyzed during the current study
  are available from the corresponding author upon reasonable request."
- **Use of Artificial Intelligence.** "No artificial intelligence tools were used in the design,
  data collection, analysis, or interpretation of this study."

The publisher's supplementary file (`601748 Supplementary Material.docx`, on the article's
dovepress.com page) holds Supplementary Table S1, "Standardized Factor Loadings from
Confirmatory Factor Analysis (CFA)", with each item's factor. It is transcribed in
`supplementary_table_s1.csv`.

## Finding

All five columns of Table 2 are reproduced exactly, 155 of 155 cells, by this Python:

```python
import numpy as np
np.random.seed(42)
mean     = np.random.uniform(3.30, 4.20, 31)    # "Mean"
sd       = np.random.uniform(0.49, 0.93, 31)    # "SD"
skewness = np.random.uniform(-0.65, -0.10, 31)  # "Skewness"
kurtosis = np.random.uniform(-0.15, 0.92, 31)   # "Kurtosis"
np.random.seed(42)
loading  = np.random.uniform(0.42, 0.83, 31)    # "Factor Loading"
# printed: mean, sd, skewness, kurtosis cut to 2 decimals (toward zero); loading rounded to 2
```

- **Ranges.** Each column is a uniform draw on the interval shown. The Skewness interval lies
  entirely below zero, so every printed skewness is negative.
- **One stream, in table order.** Mean, SD, Skewness and Kurtosis are four consecutive blocks of
  one stream: draws 1–31, 32–62, 63–93 and 94–124, in the order of the table's columns and rows.
- **Factor Loading reuses the Mean draws.** It is a uniform on 0.42–0.83 built from the same 31
  draws as Mean. Equivalently, it is the unrounded Mean rescaled,
  `0.42 + 0.41 * (mean - 3.3) / 0.9`, then rounded. So an item's loading is a fixed increasing
  function of its mean (observation 4).
- **Printing.** The first four columns match when the digits after the second decimal are cut
  off (toward zero, so −0.1228 prints as −0.12); rounding instead would reproduce only 13–17 of
  each column's 31 cells. Factor Loading matches when rounded (cutting reproduces 15 of 31). It
  is also the one column printed without trailing zeros ("0.5", "0.6").
- **No disclosure.** The paper does not say that any value in Table 2 was simulated, generated
  or illustrative.

`python replay.py` regenerates the table, compares every cell with
`table2_item_statistics.csv`, writes `compare.csv` and ends with:

    155 of 155 Table 2 value cells reproduced.

## Published vs generated values

"Published" is the cell as printed in Table 2 (minus signs as `-`). "Generated" is the output of
the script above, cut (first four columns) or rounded (Factor Loading) to two decimals, built
from `compare.csv`, which also has the unrounded values and the differences. All 155 pairs are
equal.

<table>
<tr><th rowspan="2">Item</th><th colspan="2">Mean</th><th colspan="2">SD</th><th colspan="2">Skewness</th><th colspan="2">Kurtosis</th><th colspan="2">Factor Loading</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Item 1</td><td>3.63</td><td>3.63</td><td>0.56</td><td>0.56</td><td>-0.19</td><td>-0.19</td><td>0.45</td><td>0.45</td><td>0.57</td><td>0.57</td></tr>
<tr><td>Item 2</td><td>4.15</td><td>4.15</td><td>0.51</td><td>0.51</td><td>-0.45</td><td>-0.45</td><td>0.67</td><td>0.67</td><td>0.81</td><td>0.81</td></tr>
<tr><td>Item 3</td><td>3.95</td><td>3.95</td><td>0.90</td><td>0.90</td><td>-0.49</td><td>-0.49</td><td>0.37</td><td>0.37</td><td>0.72</td><td>0.72</td></tr>
<tr><td>Item 4</td><td>3.83</td><td>3.83</td><td>0.91</td><td>0.91</td><td>-0.35</td><td>-0.35</td><td>0.40</td><td>0.40</td><td>0.67</td><td>0.67</td></tr>
<tr><td>Item 5</td><td>3.44</td><td>3.44</td><td>0.84</td><td>0.84</td><td>-0.57</td><td>-0.57</td><td>0.30</td><td>0.30</td><td>0.48</td><td>0.48</td></tr>
<tr><td>Item 6</td><td>3.44</td><td>3.44</td><td>0.62</td><td>0.62</td><td>-0.20</td><td>-0.20</td><td>-0.12</td><td>-0.12</td><td>0.48</td><td>0.48</td></tr>
<tr><td>Item 7</td><td>3.35</td><td>3.35</td><td>0.53</td><td>0.53</td><td>-0.60</td><td>-0.60</td><td>-0.03</td><td>-0.03</td><td>0.44</td><td>0.44</td></tr>
<tr><td>Item 8</td><td>4.07</td><td>4.07</td><td>0.79</td><td>0.79</td><td>-0.10</td><td>-0.10</td><td>-0.11</td><td>-0.11</td><td>0.78</td><td>0.78</td></tr>
<tr><td>Item 9</td><td>3.84</td><td>3.84</td><td>0.68</td><td>0.68</td><td>-0.22</td><td>-0.22</td><td>0.53</td><td>0.53</td><td>0.67</td><td>0.67</td></tr>
<tr><td>Item 10</td><td>3.93</td><td>3.93</td><td>0.54</td><td>0.54</td><td>-0.54</td><td>-0.54</td><td>0.18</td><td>0.18</td><td>0.71</td><td>0.71</td></tr>
<tr><td>Item 11</td><td>3.31</td><td>3.31</td><td>0.70</td><td>0.70</td><td>-0.64</td><td>-0.64</td><td>0.39</td><td>0.39</td><td>0.43</td><td>0.43</td></tr>
<tr><td>Item 12</td><td>4.17</td><td>4.17</td><td>0.50</td><td>0.50</td><td>-0.20</td><td>-0.20</td><td>0.82</td><td>0.82</td><td>0.82</td><td>0.82</td></tr>
<tr><td>Item 13</td><td>4.04</td><td>4.04</td><td>0.89</td><td>0.89</td><td>-0.26</td><td>-0.26</td><td>0.11</td><td>0.11</td><td>0.76</td><td>0.76</td></tr>
<tr><td>Item 14</td><td>3.49</td><td>3.49</td><td>0.60</td><td>0.60</td><td>-0.24</td><td>-0.24</td><td>0.28</td><td>0.28</td><td>0.51</td><td>0.51</td></tr>
<tr><td>Item 15</td><td>3.46</td><td>3.46</td><td>0.78</td><td>0.78</td><td>-0.22</td><td>-0.22</td><td>0.65</td><td>0.65</td><td>0.49</td><td>0.49</td></tr>
<tr><td>Item 16</td><td>3.46</td><td>3.46</td><td>0.62</td><td>0.62</td><td>-0.60</td><td>-0.60</td><td>0.09</td><td>0.09</td><td>0.5</td><td>0.50</td></tr>
<tr><td>Item 17</td><td>3.57</td><td>3.57</td><td>0.71</td><td>0.71</td><td>-0.45</td><td>-0.45</td><td>-0.06</td><td>-0.06</td><td>0.54</td><td>0.54</td></tr>
<tr><td>Item 18</td><td>3.77</td><td>3.77</td><td>0.73</td><td>0.73</td><td>-0.58</td><td>-0.58</td><td>0.16</td><td>0.16</td><td>0.64</td><td>0.64</td></tr>
<tr><td>Item 19</td><td>3.68</td><td>3.68</td><td>0.57</td><td>0.57</td><td>-0.17</td><td>-0.17</td><td>0.02</td><td>0.02</td><td>0.6</td><td>0.60</td></tr>
<tr><td>Item 20</td><td>3.56</td><td>3.56</td><td>0.91</td><td>0.91</td><td>-0.30</td><td>-0.30</td><td>0.84</td><td>0.84</td><td>0.54</td><td>0.54</td></tr>
<tr><td>Item 21</td><td>3.85</td><td>3.85</td><td>0.83</td><td>0.83</td><td>-0.46</td><td>-0.46</td><td>0.71</td><td>0.71</td><td>0.67</td><td>0.67</td></tr>
<tr><td>Item 22</td><td>3.42</td><td>3.42</td><td>0.90</td><td>0.90</td><td>-0.61</td><td>-0.61</td><td>0.52</td><td>0.52</td><td>0.48</td><td>0.48</td></tr>
<tr><td>Item 23</td><td>3.56</td><td>3.56</td><td>0.88</td><td>0.88</td><td>-0.47</td><td>-0.47</td><td>0.78</td><td>0.78</td><td>0.54</td><td>0.54</td></tr>
<tr><td>Item 24</td><td>3.62</td><td>3.62</td><td>0.75</td><td>0.75</td><td>-0.47</td><td>-0.47</td><td>0.70</td><td>0.70</td><td>0.57</td><td>0.57</td></tr>
<tr><td>Item 25</td><td>3.71</td><td>3.71</td><td>0.89</td><td>0.89</td><td>-0.24</td><td>-0.24</td><td>0.04</td><td>0.04</td><td>0.61</td><td>0.61</td></tr>
<tr><td>Item 26</td><td>4.00</td><td>4.00</td><td>0.52</td><td>0.52</td><td>-0.29</td><td>-0.29</td><td>0.80</td><td>0.80</td><td>0.74</td><td>0.74</td></tr>
<tr><td>Item 27</td><td>3.47</td><td>3.47</td><td>0.57</td><td>0.57</td><td>-0.16</td><td>-0.16</td><td>0.42</td><td>0.42</td><td>0.5</td><td>0.50</td></tr>
<tr><td>Item 28</td><td>3.76</td><td>3.76</td><td>0.50</td><td>0.50</td><td>-0.39</td><td>-0.39</td><td>0.71</td><td>0.71</td><td>0.63</td><td>0.63</td></tr>
<tr><td>Item 29</td><td>3.83</td><td>3.83</td><td>0.63</td><td>0.63</td><td>-0.58</td><td>-0.58</td><td>0.80</td><td>0.80</td><td>0.66</td><td>0.66</td></tr>
<tr><td>Item 30</td><td>3.34</td><td>3.34</td><td>0.66</td><td>0.66</td><td>-0.25</td><td>-0.25</td><td>0.19</td><td>0.19</td><td>0.44</td><td>0.44</td></tr>
<tr><td>Item 31</td><td>3.84</td><td>3.84</td><td>0.60</td><td>0.60</td><td>-0.23</td><td>-0.23</td><td>-0.03</td><td>-0.03</td><td>0.67</td><td>0.67</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The text's SD and loading ranges are the generator's bounds, not the table's.**
   - Means: the text's "3.31 to 4.17" equals Table 2's smallest and largest mean.
   - SDs: the text says "between 0.49 and 0.93". Table 2's SDs run from 0.50 to 0.91, and
     neither 0.49 nor 0.93 appears in the column. 0.49 and 0.93 are the bounds of the uniform
     draw that reproduces the column.
   - Loadings: the text says "between 0.42 and 0.83" (Results, Discussion and Table 4). Table 2's
     loadings run from 0.43 to 0.82, and neither 0.42 nor 0.83 appears. 0.42 and 0.83 are again
     the bounds of the reproducing draw.
2. **Table 4's per-factor loading ranges do not match Table 2.** Grouping the items by factor as
   in Supplementary Table S1 (items 1–7, 8–14, 15–21, 22–31), Table 2's loadings span 0.44–0.81,
   0.43–0.82, 0.49–0.67 and 0.44–0.74. Table 4 gives 0.51–0.83, 0.52–0.78, 0.42–0.76 and
   0.42–0.74. Only the last agrees. (The paper does not give the EFA item-to-factor assignment,
   which may differ from the CFA one.)
3. **The CFA loadings track the EFA loadings.** Supplementary Table S1's standardized loadings
   run from 0.52 to 0.84, as the text says. Each is 0.00 to 0.09 above the item's Table 2
   loading, none below, and the two columns correlate at r = 0.992.
4. **Loading is a function of the mean.** Across the 31 items, the Pearson correlation between
   Mean and Factor Loading is 1.0000 (to four decimals). Among 460 item pairs with different
   means, the item with the higher mean never has the lower loading.
5. **Skewness and kurtosis.** All 31 skewness values are negative (−0.64 to −0.10). Kurtosis runs
   from −0.12 to 0.84, negative for 5 items. All are within ±1, as the text states.
6. **Other tables.** Table 1's percentages are consistent with n = 160 (for example
   109/160 = 68.125%, printed 68.1%; 142/160 = 88.75%, printed 88.7%). Table 4's variance
   percentages add up to 64.1, as the text states.

## Not explained

- **Supplementary Table S1.** The CFA loadings correlate with the Mean draws (observation 3) but
  are not an exact function of them. `rngdetect screen` finds no generator for the column, for
  its difference from Table 2's loadings, or for its difference from the unrounded loading draw
  (`screen/s1_screen_input.csv` and its JSON output: no hits). They may have been derived from
  the Table 2 loadings in a way we could not identify.
- **Tables 1, 3, 4 and 5** have at most nine values per column, too few for a column-wise
  generator test; the screen reported nothing for them.
- **The two printing rules.** Why four columns are cut and one is rounded is not known. Cutting
  digits happens, for example, with `int(x * 100) / 100` or with string slicing; rounding with
  `np.round`, which would also explain the loadings' missing trailing zeros.

## Open checks

- Ask the authors for the item-level data that the Data Sharing Statement says is available on
  request, and recompute Table 2 from it.
- No earlier version (thesis, preprint or conference abstract) was searched for.
- The reported Cronbach's alpha, omega, ICCs, CFA fit indices and inter-subscale correlations
  cannot be recomputed from item means and SDs alone.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- `np.random.seed(42)` and `np.random.uniform(lo, hi, n)` use NumPy's legacy `RandomState`
  (MT19937); `uniform` returns `lo + (hi - lo) * random_sample()`. MATLAB's `rng(42); rand`
  gives the same doubles, so the stream is not specific to Python, but `seed(42)` with
  `np.random.uniform` is the idiomatic NumPy form.
- The `rngdetect` screen reported five blocks: Mean, SD, Skewness and Factor Loading in full,
  and Kurtosis items 18–30 only. It modelled printing as floor, which for the all-negative
  Skewness column is equivalent to cutting with bounds shifted by 0.01 (−0.64 to −0.09). Floor
  misses the five negative kurtosis values, which is why the screen's Kurtosis block covered only
  items 18–30. Cutting toward zero, with the bounds above, reproduces all 31.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'Mean' | `np.random.seed(42)`, then `3.3 + 0.9 * np.random.random_sample(31)` | `rng(42)`, then `3.3 + 0.9 * rand(31, 1)` | 0–30 | 31 of 31 |
| F1B2 | Table 2, column 'SD' | `np.random.seed(42)`, then `0.49 + 0.44 * np.random.random_sample(62)` | `rng(42)`, then `0.49 + 0.44 * rand(62, 1)` | 31–61 | 31 of 31 |
| F1B3 | Table 2, column 'Skewness' | `np.random.seed(42)`, then `-0.64 + 0.55 * np.random.random_sample(93)` | `rng(42)`, then `-0.64 + 0.55 * rand(93, 1)` | 62–92 | 31 of 31 |
| F1B4 | Table 2, column 'Factor Loading' | `np.random.seed(42)`, then `0.42 + 0.41 * np.random.random_sample(31)` | `rng(42)`, then `0.42 + 0.41 * rand(31, 1)` | 0–30 | 31 of 31 |
| F1B5 | Table 2, column 'Kurtosis' | `np.random.seed(42)`, then `-0.15 + 1.07 * np.random.random_sample(124)` | `rng(42)`, then `-0.15 + 1.07 * rand(124, 1)` | 110–123 | 13 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table2_item_statistics.csv` | Table 2 as printed (31 items, 5 columns), transcribed from the article XML |
| `supplementary_table_s1.csv` | Supplementary Table S1 (CFA standardized loadings and factor), from the publisher's supplementary file |
| `replay.py` | regenerates Table 2 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | per item and column: published, generated (exact generator output) and diff (published − generated) |
| `screen/` | `rngdetect screen` input and output for Supplementary Table S1 |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded supplementary file, for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding statement). "The authors declare that no funding was received for this study."
