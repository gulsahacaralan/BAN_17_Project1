from pyspark.sql import SparkSession
import pandas as pd

def load_data_with_spark(path):
    spark = SparkSession.builder.appName("HousePriceAnalysis").getOrCreate()
    # Spark ile büyük veri okuma simülasyonu
    df_spark = spark.read.csv(path, header=True, inferSchema=True)
    return df_spark.toPandas()