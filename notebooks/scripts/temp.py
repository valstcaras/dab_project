from databricks.connect import DatabricksSession
# gets the current session, token and configuration. Cluster id has to be provided in the configuration file or here.  
spark = DatabricksSession.builder.getOrCreate()

spark.sql("SELECT 1").show()