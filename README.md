# Do Supermarket Campaigns Actually Increase Spending?

**Question:** Is the retailer spending its marketing on customers who would buy anyway?

Using two years of loyalty-card data from 2,500 households, this project tests whether
marketing campaigns increased household spending, which customer groups the campaigns
reached, and which customers are at risk of leaving.

## Data
[dunnhumby – The Complete Journey](https://www.kaggle.com/datasets/frtgnn/dunnhumby-the-complete-journey)
- 2.6M purchase rows from 2,500 households over 102 weeks
- 30 marketing campaigns, coupons and coupon redemptions
- Demographics for 801 households

Data is not included in this repo. Download it from Kaggle into `data/`.

## Analysis plan
1. **Campaign impact:** did targeted households spend more than similar non-targeted households? (difference-in-differences)
2. **Segmentation:** who are the customers, and which groups do campaigns reach? (RFM, k-means)
3. **Retention:** which customers stop shopping, and are they being targeted? (churn analysis)

## Data cleaning (done so far)
- **Duplicates:** removed 5,164 extra copies of rows in the coupon table
- **Missing values:** no NULLs; hidden missing values handled ("Unknown" labels in demographics,
  15 blank products with no sales). Kids information rebuilt using household composition
- **Non-store products removed:** gasoline, gift cards, coupon entries, tickets and unknown items,
  plus baskets with $0 total sales. This removed 1.2% of rows but 8.4% of sales, mostly gasoline
- **Spend measure:** `sales_value`, the amount the store receives after loyalty-card discounts

Details and reasoning are in `notebooks/01_setup_and_cleaning.ipynb`.

## Key findings
_In progress._

## Tools
SQL (DuckDB) · Python (pandas, statsmodels, scikit-learn) · Tableau

## How to run
1. Download the data into `data/`
2. `pip install -r requirements.txt`
3. `python src/load_data.py`
4. Run the notebooks in order

## Limitations
- Data is from an older, anonymised study. Shopping has shifted online since, but the
  targeting question applies equally to app vouchers
- Demographics are available for only 801 of 2,500 households
