import dlt 

@dlt.table
#Source for scd type 2 
def order_stg():
  df = spark.readStream.table("olist_catalog.olist_silver_transformations.olist_orders")
  return df

#Target for scd type 2
dlt.create_streaming_table("olist_gold_orders")

dlt.create_auto_cdc_flow(
    target = "olist_gold_orders",
    source = "order_stg",
    keys = ["order_id"],
    sequence_by = "last_updated_at",
    stored_as_scd_type = 2,
    track_history_column_list = None,
    once = False
)
