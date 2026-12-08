# Shelf-Space Optimizer: Assortment Cut Analysis

**Question:** If a grocery store must cut part of its product range, which products
should go, and who is affected?

Built on the Instacart Online Grocery Shopping Dataset (2017, US, ~3.2M prior
orders, 32M order lines, ~49.7K products). SQL (DuckDB) + Python.

## Key findings
- **Orders are highly concentrated.** 787 products (1.6% of the range) make up
  50% of all items ordered, and 4,538 (9.1%) make up 80%.
- **Cutting the long tail looks almost free on items, but not on customers.**
  Cutting the least-ordered 30% of products removes 0.5% of items, but leaves
  4.3% of baskets incomplete and affects the regular purchases of 3.4% of customers.
- **The result depends on how "regular customer" is defined.** At a 30% cut,
  customers losing a regular item range from 1.0% (5+ purchases) to 7.8%
  (2+ purchases); 3.4% at 3+ purchases (95% CI 3.3-3.5%).
- **Two cut strategies trade off.** Cutting by fewest regular buyers (instead of
  fewest orders) lowers customer impact (2.2% vs 3.4%) but leaves more baskets
  incomplete (5.1% vs 4.3%). It does not beat the order-based cut when "regular"
  means 2+ purchases.
- **Basket links:** among the top 1,000 products, same-aisle pairs (flavour
  variants) are most strongly linked (median lift 2.9), but ~30K cross-aisle
  pairs also have lift above 2 (e.g. hot dog buns with beef franks).
- **Timing:** reorder rate varies by 2.9 points across days and 9.0 points across
  hours (55.5% at 2 AM to 64.5% at 7 AM). Differences are associated with timing,
  not caused by it.

## Method
1. Loaded 5 CSVs into DuckDB; built a product summary (orders, reorder rate, users).
2. Concentration analysis with CTEs and window functions (running share of orders).
3. Cut simulator measuring three costs: items lost, baskets incomplete,
   customers losing a regular item (bought 3+ times).
4. Sensitivity test on the "regular" definition (2+, 3+, 5+) with Wilson 95% CIs.
5. Compared two cut strategies under all three definitions.
6. Market basket analysis (support, confidence, lift) on the top 1,000 products.
7. Reorder-rate statistics by day and hour, with confidence intervals and effect sizes.
8. "At a 30% cut, cutting by fewest regular buyers hurt 1.25 points fewer customers than cutting by fewest orders (95% bootstrap CI -1.31 to -1.20, 500 resamples). The advantage holds only when 'regular' means 3+ purchases, and it comes at the cost of more incomplete baskets (5.1% vs 4.3%)."

## Limitations
- No price or revenue data, so "importance" is based on orders and repeat buying,
  not profit.
- 2017 US data from a single retailer platform.
- "Regular customer" (3+ purchases) is my definition; results change with it.
- Basket analysis covers only the top 1,000 products, which cannot identify
  anchors among cut candidates.
- Day-of-week codes (0-6) are unlabeled in the source data.
- Statistical significance is near-automatic at this sample size, so effect sizes
  are reported alongside confidence intervals.

## Files
- `analysis.ipynb`: full analysis
- `outputs/`: charts and small summary CSVs
- Raw data is not included. Download it from Kaggle (Instacart Online Grocery
  Shopping Dataset) and place it in `data/raw/`.

## Data source
Instacart Online Grocery Shopping Dataset 2017. Not for commercial use.

Streamlit app link
**Live app:** https://instacart-shelf-space-optimizer-87wuahv32mjnbxzuwlk2tc.streamlit.app/
**Cut strategies compared with bootstrap CIs.** At a 30% cut, cutting by fewest
  regular buyers hurts 1.25 points fewer customers than cutting by fewest orders
  (95% CI -1.31 to -1.20, 500 resamples), but leaves more baskets incomplete
  (5.1% vs 4.3%). The advantage holds only when "regular" means 3+ purchases.
- **Heavy shoppers are hit hardest.** At a 30% cut by fewest orders, 8.4% of heavy
  shoppers (26+ orders) lose a regular item vs 1.3% of light shoppers (10 or fewer).
  Heavy shoppers are 17% of customers but about 43% of those affected.

## How to run
1. Download the Instacart dataset from Kaggle and put the CSVs in `data/raw/`
2. `pip install -r requirements.txt`
3. `python3 load_data.py` (builds the database)
4. Open `analysis.ipynb` and run all cells
5. `streamlit run app.py` for the simulator

## Files
- `analysis.ipynb`: full analysis
- `app.py`: Streamlit cut simulator
- `load_data.py`: builds the DuckDB database from the raw CSVs
- `outputs/`: charts and small summary tables
- Raw data is not included (Instacart terms).
- **Validated on unseen orders.** Cut rankings were built from past orders only,
  then tested on 131K customers' last orders (`order_products__train`). A 30% cut
  by fewest orders left 6.2% of those baskets incomplete, vs 4.3% for the same
  customers' past orders, so in-sample estimates understate real damage by about
  1.5x. The strategy trade-off held: cutting by regular buyers hurt fewer regular
  purchases (0.36% vs 0.62%) but broke more baskets (7.4% vs 6.2%).
