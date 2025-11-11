import dlt 

expectations = {
  "rule_1" : "customer_id is NOT NULL"
}
@dlt.table
@dlt.expect_all_or_drop(expectations)
#Source for scd type 2 
def user_stg():
  df = spark.readStream.table("olist_catalog.olist_silver_transformations.olist_customer")
  return df

#Target for scd type 2
dlt.create_streaming_table(
  name = "olist_gold_customer",
  expect_all_or_drop = expectations
 )

dlt.create_auto_cdc_flow(
    target = "olist_gold_customer",
    source = "user_stg",
    keys = ["customer_id"],
    sequence_by = "last_updated_at",
    stored_as_scd_type = 2,
    track_history_column_list = None,
    once = False
)
