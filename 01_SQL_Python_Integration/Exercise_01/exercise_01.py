
# =====================================================
# KALINAW RETAIL GROUP
# EXERCISE 1: Q3 2026 STORE PERFORMANCE REPORT
# DATABASE PROFILING AND VALIDATION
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


# =====================================================
# STEP 4: INITIAL DATABASE PROFILING
# =====================================================

# 4.1 Sample records

query_sample = """
SELECT TOP 5 *
FROM dbo.SalesOrders;
"""

df_sample = pd.read_sql_query(query_sample, connection)

print("\nSAMPLE RECORDS")
print(df_sample)


# 4.2 Date range and total records

query_date_profile = """
SELECT
    MIN(OrderDate) AS EarliestOrderDate,
    MAX(OrderDate) AS LatestOrderDate,
    COUNT(OrderID) AS TotalOrders
FROM dbo.SalesOrders;
"""

df_date_profile = pd.read_sql_query(
    query_date_profile, connection
)

print("\nDATE PROFILE")
print(df_date_profile.to_string(index=False))


# 4.3 Order counts by status

query_status_profile = """
SELECT
    Status,
    COUNT(OrderID) AS TotalOrders
FROM dbo.SalesOrders
GROUP BY Status
ORDER BY TotalOrders DESC;
"""

df_status_profile = pd.read_sql_query(
    query_status_profile, connection
)

print("\nORDER STATUS PROFILE")
print(df_status_profile.to_string(index=False))


# =====================================================
# STEP 5: Q3 2026 SALESORDERS VALIDATION
# =====================================================

# Reporting period:
# July 1, 2026 to September 30, 2026

# 5.1 Total Q3 orders

query_q3_orders = """
SELECT
    COUNT(OrderID) AS Q3Orders
FROM dbo.SalesOrders
WHERE OrderDate >= '2026-07-01'
  AND OrderDate < '2026-10-01';
"""

df_q3_orders = pd.read_sql_query(
    query_q3_orders, connection
)

print("\nTOTAL Q3 ORDERS")
print(df_q3_orders.to_string(index=False))


# 5.2 Q3 orders by status

query_q3_status = """
SELECT
    Status,
    COUNT(OrderID) AS TotalOrders
FROM dbo.SalesOrders
WHERE OrderDate >= '2026-07-01'
  AND OrderDate < '2026-10-01'
GROUP BY Status
ORDER BY TotalOrders DESC;
"""

df_q3_status = pd.read_sql_query(
    query_q3_status, connection
)

print("\nQ3 ORDERS BY STATUS")
print(df_q3_status.to_string(index=False))


# =====================================================
# STEP 6: DUPLICATE VALIDATION
# =====================================================

query_duplicate_orders = """
SELECT
    OrderID,
    COUNT(*) AS DuplicateCount
FROM dbo.SalesOrders
GROUP BY OrderID
HAVING COUNT(*) > 1;
"""

df_duplicate_orders = pd.read_sql_query(
    query_duplicate_orders, connection
)

print("\nDUPLICATE ORDERID VALIDATION")
print(df_duplicate_orders.to_string(index=False))


# =====================================================
# STEP 7: MISSING VALUE VALIDATION
# =====================================================

query_missing_values = """
SELECT
    COUNT(CASE WHEN OrderID IS NULL THEN 1 END)
        AS MissingOrderID,

    COUNT(CASE WHEN OrderNumber IS NULL THEN 1 END)
        AS MissingOrderNumber,

    COUNT(CASE WHEN StoreID IS NULL THEN 1 END)
        AS MissingStoreID,

    COUNT(CASE WHEN CustomerID IS NULL THEN 1 END)
        AS MissingCustomerID,

    COUNT(CASE WHEN OrderDate IS NULL THEN 1 END)
        AS MissingOrderDate,

    COUNT(CASE WHEN Status IS NULL THEN 1 END)
        AS MissingStatus

FROM dbo.SalesOrders;
"""

df_missing_values = pd.read_sql_query(
    query_missing_values, connection
)

print("\nMISSING VALUE VALIDATION")
print(df_missing_values.to_string(index=False))


# =====================================================
# STEP 8: REFERENTIAL INTEGRITY VALIDATION
# =====================================================

# All relationship checks consolidated into one query.

query_relationship_validation = """

-- 1. SalesOrders to Stores

SELECT
    'SalesOrders - Stores' AS Relationship,
    COUNT(*) AS UnmatchedRecords
FROM dbo.SalesOrders AS so
LEFT JOIN dbo.Stores AS s
    ON so.StoreID = s.StoreID
WHERE so.StoreID IS NOT NULL
  AND s.StoreID IS NULL

UNION ALL

-- 2. SalesOrders to Customers

SELECT
    'SalesOrders - Customers',
    COUNT(*)
FROM dbo.SalesOrders AS so
LEFT JOIN dbo.Customers AS c
    ON so.CustomerID = c.CustomerID
WHERE so.CustomerID IS NOT NULL
  AND c.CustomerID IS NULL

UNION ALL

-- 3. SalesOrderLines to Products

SELECT
    'SalesOrderLines - Products',
    COUNT(*)
FROM dbo.SalesOrderLines AS sol
LEFT JOIN dbo.Products AS p
    ON sol.ProductID = p.ProductID
WHERE sol.ProductID IS NOT NULL
  AND p.ProductID IS NULL

UNION ALL

-- 4. SalesOrderLines to SalesOrders

SELECT
    'SalesOrderLines - SalesOrders',
    COUNT(*)
FROM dbo.SalesOrderLines AS sol
LEFT JOIN dbo.SalesOrders AS so
    ON sol.OrderID = so.OrderID
WHERE sol.OrderID IS NOT NULL
  AND so.OrderID IS NULL

UNION ALL

-- 5. Inventory to Stores

SELECT
    'Inventory - Stores',
    COUNT(*)
FROM dbo.Inventory AS i
LEFT JOIN dbo.Stores AS s
    ON i.StoreID = s.StoreID
WHERE i.StoreID IS NOT NULL
  AND s.StoreID IS NULL

UNION ALL

-- 6. Inventory to Products

SELECT
    'Inventory - Products',
    COUNT(*)
FROM dbo.Inventory AS i
LEFT JOIN dbo.Products AS p
    ON i.ProductID = p.ProductID
WHERE i.ProductID IS NOT NULL
  AND p.ProductID IS NULL;

"""

df_relationship_validation = pd.read_sql_query(
    query_relationship_validation, connection
)

print("\nREFERENTIAL INTEGRITY VALIDATION")
print(df_relationship_validation.to_string(index=False))


