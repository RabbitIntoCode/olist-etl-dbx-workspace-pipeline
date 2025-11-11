import dlt 

@dlt.table
#Source for scd type 2 
def order_payments_stg():
  df = spark.readStream.table("olist_catalog.olist_silver_transformations.olist_order_payments")
  return df

#Target for scd type 2
dlt.create_streaming_table("olist_gold_order_payments")

dlt.create_auto_cdc_flow(
    target = "olist_gold_order_payments",
    source = "order_payments_stg",
    keys = ["order_id", "payment_sequential"],
    sequence_by = "last_updated_at",
    stored_as_scd_type = 2,
    track_history_column_list = None,
    once = False
)
