# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

import requests

print(requests)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from datetime import datetime
print(f"Hello from Dev! Deployed at {datetime.now():%Y-%m-%d %H:%M}")
print("Dev → Test → Prod, no manual steps")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ChristmasGreeting").getOrCreate()

# Create a small DataFrame and print a festive message from it
df = spark.createDataFrame([("Merry Christmas from PySpark! 🎄",)], ["message"])
print(df.first()["message"])

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print('I made a change')

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
