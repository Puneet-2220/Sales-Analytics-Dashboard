# E-Commerce Sales & Profit Analytics Dashboard

An interactive business analytics dashboard built with **Python, Pandas, Plotly, and Streamlit** to track revenue, profit margins, regional performance, and category trends.

👉 **[Live Demo](https://sales-analytics-dashboard-tonpmwroqduqumlwpgobbg.streamlit.app/)**

### Key Features
- **KPI Overview:** Displays Total Sales, Total Profit, Profit Margin %, and Total Orders.
- **Interactive Filters:** Filter dynamically by **Region** and **Category** from the sidebar.
- **Visualizations (Plotly):**
  - Monthly Sales vs. Profit Trend
  - Category-wise Sales & Profit Comparison
  - Regional Sales Share (Donut Chart)
  - Product-wise Total Profit Breakdown
- **Business Insights:** Automatically flags negative-profit orders linked to high discounts.

### Tech Stack
- **Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Plotly Express
- **Web App:** Streamlit

### Run Locally
```bash
git clone [https://github.com/Puneet-2220/Sales-Analytics-Dashboard.git](https://github.com/Puneet-2220/Sales-Analytics-Dashboard.git)
cd Sales-Analytics-Dashboard
pip install -r requirements.txt
streamlit run app.py
