# 2026 Revenue & Budget Analysis – Minh An Distribution

Analysis of sales data for a distribution company (fictional data) using **Python (pandas, matplotlib, seaborn)**, answering three questions from the CFO:
**How much did we sell? Where do we make profit? Did we hit the budget?**

## Data
- `minh_an_2026.xlsx` – 1,171 sales transactions in 2026 (3 regions, 3 channels, 8 products) + monthly revenue budget by region.

## Files
- `MinhAn.py` – analysis code (comments in Vietnamese)
- `minh_an_2026.xlsx` – data (fictional)
- `*.png` – charts (labels in Vietnamese)

## Steps
1. Data cleaning: removed 6 duplicate rows, handled 4 missing sales channels
2. Calculated revenue, COGS and gross profit
3. Analysed by month, region, category, product and channel
4. Compared actuals with budget (Budget vs Actual)
5. Visualised results and made recommendations

## Key findings
- Revenue of 7.0 billion VND, **98.5%** of budget; gross margin **28.3%**.
- Strong seasonality: peaks in February (Tet) and December, lowest in March.
- Home Appliances generates 53% of revenue with the highest margin (29.5%); Beverages has the lowest margin (26.5%).

![Actual vs Budget](thuc_te_vs_ngan_sach.png)
![Margin by category](bien_nhom_hang.png)
![% of budget by region](pct_theo_vung.png)

## Recommendations
- Build the budget and inventory plan around seasonality.
- Review discount terms for Beverages in the Supermarket channel.

## Tools
Python 3, pandas, matplotlib, seaborn, VS Code
