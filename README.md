# Do Supermarket Campaigns Actually Increase Spending?

**Question**: Is the retailer spending its marketing budget on customers who would make those purchases anyway?

Using 2 years of loyalty-card data from 2,500 households at one supermarket chain, this project tests whether marketing campaigns increased household spending, which types of shoppers the campaigns reach, and whether they reach the customers who are about to leave.

## Key findings
1. No robust evidence that campaigns increased spending. Across the three largest campaigns (approximately 1,100 households each), the difference-in-differences estimates were not consistently different from zero. The two initially significant effects disappeared when targeted households were compared with never-targeted households with similar pre-campaign spending. This means the effect is uncertain, not that it is zero.

2. Campaigns overwhelmingly target customers who already shop the most. 98% of frequent top-up shoppers and 84% of big-basket shoppers received campaigns, compared with just 16% of occasional shoppers. Heavy shoppers also redeem the most coupons without measurably increasing their spending, suggesting that discounts may largely subsidise purchases they would have made anyway. But this cannot be confirmed because almost all heavy shoppers were targeted, just a hypothesis. 

3. The customers most at risk of leaving receive little attention. A recent gap in shopping, rather than low shopping frequency, is the strongest warning sign of churn (logistic regression, AUC = 0.887). Among the 249 households with the highest predicted churn risk (top 10%), 36.5% churned, about 8 times the rate among other households, yet none of them received a campaign afterwards. These households spend only about $4 a week, so the bigger opportunity is heavy shoppers who cut back.

**Summary**: the retailer spends its campaigns on customers who would buy anyway, while campaigns don't respond when valuable customers start to cut back on spending. A random holdout would give a more reliable proof that they add sales.

## Recommendations
1. **Test whether campaigns aimed at heavy shoppers add sales**
Frequent top-up and big-basket shoppers receive 82.5% of campaigns contacts. Part 1 Campaign impact found no robust evidence that the three largest campaigns raised spending, but it could not measure the effect of campaigns on heavy shoppers reliably because almost all of them were targeted. They are also the most likely to redeem coupons, possibly on purchases they would have made anyway. Holding back campaigns from a random part of this group would show whether these contacts actually add sales (A/B test)

2. **Pilot an early alert for heavy shoppers who drop below their own usual level**
In the final 12 weeks, 140 households lapsed (still shopping, but at under 30% of their usual trip rate). Before that, they spent about 242000 dollars a year, and just 59 heavy shoppers accounted for about 170000 dollars of it. There is no clear sign that current campaign targeting responds to such drops. A weekly check of each heavy shopper's trips against their usual rate could flag these customers early. The pilot should also test which offers win those customers back, since 59% of lapsing frequent top-up shoppers were sent a campaign in those same 12 weeks

3. **Build a random holdout into every campaign, large enough to detect a realistic effect**
Campaigns were sent to chosen households, so their true effect cannot be measured reliably. Randomly holding back part of each target list would fix this. Small campaigns, including those triggered by a drop in shopping, need a larger holdout (up to half the list, a even split gives the clearest comparison we can get from a small list) or results pooled over several months

## Data
[dunnhumby – The Complete Journey](https://www.kaggle.com/datasets/frtgnn/dunnhumby-the-complete-journey)
- 2.6M purchase rows from 2,500 households over 102 weeks, at one supermarket chain
- 30 marketing campaigns, coupons and coupon redemptions
- Demographics for 801 households

Data is not included in this repo. Download it from Kaggle into `data/`

## Analysis
**Part 1: Campaign impact**
Difference-in-differences with household and week fixed effects on campaigns 8, 13 and 18, comparing targeted with never-targeted households. Repeated within spending groups, comparing targeted households only with never-targeted households who had a similar average weekly spend in earlier weeks (similar spending levels), to avoid regression to the mean.

**Part 2: Segmentation**
Characterised each household using seven behaviour features: recency, frequency, monetary, basket size, store-brand share, discount share, departments. Applied k-means clustering with k = 4 to identify distinct customer segments: occasional, budget, big-basket, and frequent top-up shoppers. Then linked these segments to campaign reach, coupon redemption and customer demographics, using chi-square tests to examine differences in targeting and shopping behaviour across groups.

**Part 3: Retention**
Churn analysis. Defined a clear analysis cut-off, using weeks 18-89 as observation weeks to capture historical shopping behaviour and weeks 90-101 as outcome week to measure churn and lapsing. Built a logistic regression model using observation-period features only, ensuring that future shopping behaviour did not leak into the predictors. Used the model to identify households at high risk of churn, then examined whether these households were subsequently reached by marketing campaigns to assess whether promotional efforts were reaching customers most at risk of disengaging. 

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

## Notebooks
1. `01_setup_and_cleaning.ipynb`: data checks and cleaning decisions
2. `02_core_table.ipynb`: household-week spend and trips table
3. `03_campaign_impact.ipynb`: Part 1
4. `04_segmentation.ipynb`: Part 2
5. `05_retention.ipynb`: Part 3


## Tools
SQL (DuckDB) · Python (pandas, pyfixest, statsmodels, scikit-learn) · Tableau

## How to run
1. Download the data into `data/`
2. `pip install -r requirements.txt`
3. `python src/load_data.py`
4. Run the notebooks in order

## Limitations
- Campaigns were not randomly assigned (retailer chose who got each campaign, mostly heavy shoppers), so we cannot just simply compare targted and never-targeted households because they were different to begin with. Difference-in-differences gets around this by comparing changes, but only works with the parallel trends assumption, where both groups would have changed their spending in the same way without the campaign
- To measure the campaign's effect on heavy spenders, we need heavy spenders who weren't targeted, to show what happens without the campaign. But almost no heavy spenders were left untargeted, so the effect for them cannot be measured reliably
- Only total spend at this supermarket chain is measured. Campaigns might still change what people buy, for example getting them to switch to a promoted brand, even if their total spend stays the same, and this analysis wouldn't detect that
- Segments overlap (silhouette 0.16–0.18), and demographics cover only 801 households, mostly heavy shoppers
- The churn cut-off (week 89) is an analysis choice, not a date the retailer used, and only 5 campaigns started after the cutoff date to examine whether at-risk households were targeted by later campaigns. 
- Data is from an older, anonymised study. Shopping has shifted online since, but the targeting question applies equally to app vouchers
