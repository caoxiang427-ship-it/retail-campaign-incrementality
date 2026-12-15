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
1. **Campaign impact:** did targeted households spend more than similar households that were
   never targeted? (difference-in-differences, focusing on the three largest campaigns,
   each reaching ~1,100 households)
2. **Segmentation:** who are the customers, and which groups do campaigns reach?
   (RFM, k-means; demographics as a secondary profile)
3. **Retention:** which customers stop shopping, and are they being targeted?
   (churn defined as stopping shopping within the stable period)

## Data cleaning
- **Duplicates:** removed 5,164 extra copies of rows in the coupon table
- **Missing values:** 
    - No NULLs
    - Hidden missing values handled ("Unknown" labels in demographics, 15 blank products with no sales)
    - Kids information rebuilt using household type and size
    - Marital status not used (43% unknown)
- **Non-store products removed:** gasoline, gift cards, coupon entries, tickets and unknown items,
  plus baskets with $0 total sales. This removed 1.2% of rows but 8.4% of sales, mostly gasoline
- **Spend measure:** `sales_value`, the amount the store receives after loyalty-card discounts
- **Table links:** every purchase matches a product, and every campaign household,
  campaign and redeemed coupon links correctly
- **Time:** 
    - households were added to the study gradually over weeks 1–17, and weeks 1 and 102 are partial
    - Week-by-week analysis uses the stable period, **weeks 18–101**
- **Campaigns:** 
    - all start in week 33 or later (after week 18 ✅)
    - 2 campaigns that run past the data (after week 101) are excluded from the campaign comparison
    - 916 households were never targeted (used as comparison group)

## Core table
`hh_week`: 
- one row per household per week (weeks 18–101) with spend and number of trips 
- weeks with no shopping are 0
- 209,568 rows, 2,500 households, totals checked against the cleaned data

## Notebooks
1. `01_setup_and_cleaning.ipynb`: data checks and cleaning decisions
2. `02_core_table.ipynb`: builds the household-week table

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
- Campaigns were not randomly assigned, so campaign effects are estimated by comparing
  with similar never-targeted households, not proven
- Households joined the study at different times, so a household's first purchase in the data
  is not when it became a customer. Retention is measured by whether customers stop purchasing, not how long they have been customers
- Demographics are available for only 801 of 2,500 households