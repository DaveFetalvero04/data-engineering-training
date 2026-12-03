
# =====================================================
# KALINAW RETAIL GROUP
# EXERCISE 1: Q3 2026 STORE PERFORMANCE REPORT
# =====================================================

# STEP 1: IMPORT LIBRARIES

import pyodbc
import pandas as pd
import os
from dotenv import load_dotenv


# STEP 2: LOAD DATABASE CONFIGURATION

load_dotenv()

server = os.getenv("DB_SERVER")
database = os.getenv("DB_DATABASE")
driver = os.getenv("DB_DRIVER")


# STEP 3: CREATE DATABASE CONNECTION

connection_string = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

connection = pyodbc.connect(connection_string)

print("Successfully connected to SQL Server!")


# STEP 4: EXTRACT DATA

query = """
SELECT TOP 5 *
FROM dbo.SalesOrders;
"""

df = pd.read_sql_query(query, connection)


# STEP 5: INITIAL DATA INSPECTION

print("\nSample Records:")
print(df.head())

print("\nDataFrame Information:")
df.info()

print("\nDataFrame Description:")
print(df.describe())

print("\nDataFrame Shape:")
print(df.shape)

print("\nDataFrame Columns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)
