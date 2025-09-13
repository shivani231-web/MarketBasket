# 🛒 Market Basket Analysis

This project performs **Market Basket Analysis** using the **Apriori algorithm** to discover product bundle opportunities.  
It includes data preprocessing, association rule mining, and an interactive dashboard for visual insights.

---

## 📊 Key Features
- Employed **Apriori algorithm** for mining frequent itemsets.
- Generated rules with **support, confidence, and lift metrics**.
- Built a **dashboard** to visualize insights and highlight product bundling opportunities.

---

## 📂 Project Structure
MarketBasketAnalysis/
│── data.xlsx # Transaction dataset
│── market_basket_rules.xlsx # Association rules generated
│── market_basketAnalysis.py # Python script (Apriori + rule generation)
│── MarketBasket_Dashboard.html # Interactive dashboard
│── README.md # Project documentation
## ⚙️ How to Run
1. Clone or download this repository.
2. Install required Python libraries:
   ```bash
   pip install pandas mlxtend openpyxl
Run the script:
python market_basketAnalysis.py
Open the dashboard:
Double-click MarketBasket_Dashboard.html
Or host it locally using:
python -m http.server

📈 Dashboard Preview
The dashboard provides:
Frequent itemsets and their support values
Association rules with confidence and lift
Interactive filtering for insights