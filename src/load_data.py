import duckdb

con = duckdb.connect("dunnhumby.duckdb") 

files = ["transaction_data", "hh_demographic", "product",
         "campaign_table", "campaign_desc", "coupon", "coupon_redempt"]

for f in files:
    con.execute(f"CREATE OR REPLACE TABLE {f} AS SELECT * FROM read_csv_auto('data/{f}.csv')")
    print(f, con.execute(f"SELECT COUNT(*) FROM {f}").fetchone()[0], "rows")