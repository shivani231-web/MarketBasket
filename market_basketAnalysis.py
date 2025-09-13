# ================================
# Market Basket Analysis (Python Script Version)
# ================================

# 1. Import libraries
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
import matplotlib.pyplot as plt

# 2. Load dataset (your file: data.xlsx)
data = pd.read_excel("data.xlsx")   # 👈 use your actual file name
print("Loaded Excel file successfully")
print("Shape:", data.shape)
print(data.head())
# 3. Data cleaning
data = data.dropna()
data = data[['InvoiceNo', 'Description', 'Quantity']]  # keep relevant columns
data = data[data['Quantity'] > 0]
data['InvoiceNo'] = data['InvoiceNo'].astype(str)
data['Description'] = data['Description'].astype(str).str.strip().str.lower()

print("\nCleaned data shape:", data.shape)

# 4. Convert to basket format
basket = (data.groupby(['InvoiceNo', 'Description'])['Quantity']
    .sum().unstack().reset_index().fillna(0)
    .set_index('InvoiceNo'))

# Convert to 1/0
basket = basket.applymap(lambda x: 1 if x > 0 else 0)

print("\nBasket shape:", basket.shape)
print(basket.head())

# 5. Run Apriori
frequent_itemsets = apriori(basket, min_support=0.02, use_colnames=True)
print("\nFrequent itemsets found:", frequent_itemsets.shape[0])
print(frequent_itemsets.sort_values('support', ascending=False).head(10))

# 6. Generate association rules
rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)
rules = rules.sort_values("lift", ascending=False)

print("\nTop 10 rules:")
print(rules[['antecedents','consequents','support','confidence','lift']].head(10))

# 7. Save to CSV
rules.to_csv("market_basket_rules.csv", index=False)
print("\nRules saved to market_basket_rules.csv")

