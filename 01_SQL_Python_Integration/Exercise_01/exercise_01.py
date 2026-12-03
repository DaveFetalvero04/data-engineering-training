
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

query_max_min = """
    SELECT
        MAX(OrderDate) AS EarliestOrderDate,
        MIN(OrderDate) AS LatestOrderDate,
        COUNT(OrderID) AS TotalOrders
    FROM dbo.SalesOrders;
   
"""

df_max_min = pd.read_sql_query(query_max_min, connection)
print(df_max_min)

query_status = """
SELECT
	COUNT(Status) AS CountStatus,
    Status
FROM dbo.SalesOrders 
GROUP BY Status;

"""
df_status = pd.read_sql_query(query_status, connection)
print(df_status)

query_Q3_orders = """
SELECT
	COUNT(OrderID) AS Q3Orders
FROM dbo.SalesOrders
WHERE	OrderDate >= '2026-07-01' AND
		OrderDate <= '2026-10-01'

"""
df_Q3_orders = pd.read_sql_query(query_Q3_orders, connection)
print(df_Q3_orders)

query_Q3_count = """
SELECT
	COUNT(OrderID),
	Status
FROM dbo.SalesOrders
WHERE	OrderDate >= '2026-07-01' AND
		OrderDate <= '2026-10-01'
GROUP BY Status

"""
df_Q3_count = pd.read_sql_query(query_Q3_count, connection)
print(df_Q3_count)

query_duplicate_OrderID = """
SELECT
	OrderID,
	COUNT(*) AS CountOrderID
FROM dbo.SalesOrders
GROUP BY OrderID
HAVING COUNT(*) > 1

"""
df_duplicate_OrderID = pd.read_sql_query(query_duplicate_OrderID, connection)
print(df_duplicate_OrderID)