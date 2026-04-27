"""
=============================================================
  Week 2 — Data Analysis with Pandas
  SOLUTIONS — Instructor Reference
  (Share with students AFTER workshop)
=============================================================
"""

import pandas as pd
import numpy as np

print("=" * 60)
print("  WEEK 2 PANDAS WORKSHOP — SOLUTIONS")
print("=" * 60)

# ─────────────────────────────────────────────────────────────
# EXERCISE 1 — Series Basics
# ─────────────────────────────────────────────────────────────
print("\n--- Exercise 1 Solutions ---\n")

temps = pd.Series(
    [22, 25, 19, 28, 30, 24, 21],
    index=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    name='Temperature'
)
print(temps)

print("\nHottest day:  ", temps.idxmax(), "->", temps.max(), "°C")
print("Coldest day:  ", temps.idxmin(), "->", temps.min(), "°C")
print("Average temp: ", round(temps.mean(), 2), "°C")

print("\nDays with temp > 24:")
print(temps[temps > 24])

print("\nTemps + 2 degrees:")
print(temps + 2)


# ─────────────────────────────────────────────────────────────
# EXERCISE 2 — DataFrame Creation
# ─────────────────────────────────────────────────────────────
print("\n--- Exercise 2 Solutions ---\n")

df_products = pd.DataFrame({
    'Product':  ['Rice 5kg', 'Sugar 1kg', 'Tea 200g', 'Milk 1L', 'Bread'],
    'Category': ['Grocery', 'Grocery', 'Beverage', 'Dairy', 'Bakery'],
    'Price':    [850, 180, 320, 220, 120],
    'Stock':    [120, 45, 80, 30, 60],
    'Rating':   [4.5, 3.8, 4.2, 4.7, 3.5]
})

print("Shape:    ", df_products.shape)
print("\nDtypes:\n", df_products.dtypes)
print("\nStats:\n",  df_products.describe())

print("\nProduct & Price:")
print(df_products[['Product', 'Price']])

print("\nHigh-stock, high-rated:")
print(df_products[(df_products['Stock'] > 50) & (df_products['Rating'] >= 4)])

df_products['Discounted_Price'] = (df_products['Price'] * 0.85).round(2)
print("\nWith discount column:")
print(df_products[['Product', 'Price', 'Discounted_Price']])

print("\nSorted:")
print(df_products.sort_values(['Rating', 'Price'], ascending=[False, True]))


# ─────────────────────────────────────────────────────────────
# EXERCISE 3 — Indexing & Selection
# ─────────────────────────────────────────────────────────────
print("\n--- Exercise 3 Solutions ---\n")

df = pd.read_csv('data/students.csv')

# 3a
print("First 3 students (.iloc):")
print(df.iloc[0:3])

# 3b
print("\nStudents from Karachi (.loc):")
print(df.loc[df['City'] == 'Karachi'])

# 3c
df_indexed = df.set_index('StudentID')
print("\nStudent S003:")
print(df_indexed.loc['S003'])

# 3d — find column positions
score_col = df.columns.get_loc('Score')
grade_col = df.columns.get_loc('Grade')
print(f"\nRows 2-4, Score (col {score_col}) & Grade (col {grade_col}):")
print(df.iloc[1:4, [score_col, grade_col]])

# 3e — highest scorer per city
print("\nHighest scorer per city:")
idx = df.groupby('City')['Score'].idxmax()
print(df.loc[idx, ['Name', 'City', 'Score']])
