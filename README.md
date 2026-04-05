# SAP Inventory Demand Forecasting

An AI-powered demand forecasting model for inventory management, built to demonstrate how machine learning can complement **SAP MM (Materials Management)** and **SAP PLM (Product Lifecycle Management)** supply chain planning workflows.

This project bridges hands-on SAP enterprise experience with Data Science foundations — reflecting how intelligent automation and predictive analytics are increasingly embedded into SAP S/4HANA and SAP BTP through tools like **SAP AI Core** and **SAP Joule**.

---

## Business Context

In SAP-driven supply chains, inventory planning is traditionally handled through SAP MM modules using historical consumption data and manual reorder points. This project simulates how an AI/ML forecasting layer can sit alongside such ERP data to:

- Predict future inventory demand based on historical sales trends and promotional activity
- Reduce overstock and stockout risk — a core objective in SAP MM materials planning
- Demonstrate the kind of AI-driven demand intelligence that SAP embeds natively into S/4HANA via SAP IBP (Integrated Business Planning) and BTP AI services

---

## Project Overview

| Item | Detail |
|------|--------|
| **Domain** | Supply Chain / Inventory Management |
| **SAP Alignment** | SAP MM, SAP PLM, SAP S/4HANA, SAP BTP AI Core |
| **Model** | Linear Regression (scikit-learn) |
| **Dataset** | Synthetically generated 2-year daily sales data |
| **Evaluation** | Mean Absolute Error (MAE), R² Score |
| **Output** | 7-day demand forecast + demand trend visualization |

---

## Features

- **2 years of synthetic daily sales data** with realistic seasonality, trend, and promotional effects
- **Exploratory Data Analysis (EDA)** with demand trend visualization (`demand_trend.png`)
- **Linear Regression model** trained on day number and promotion flag as features
- **Model evaluation** using MAE and R² Score
- **7-day forward forecast** for inventory replenishment planning

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/sramanaghosh/sap-inventory-demand-forecasting.git
cd sap-inventory-demand-forecasting
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the model
```bash
python inventory_project.py
```

### Expected Output
```
Model Training Complete.
Mean Absolute Error: X.XX units
Accuracy (R2 Score): 0.XX

Forecast for Next 7 Days: [XX XX XX XX XX XX XX]
```
A demand trend chart (`demand_trend.png`) will also be saved in the project directory.

---

## SAP Connection

Having worked as an **SAP PLM Techno-Functional Consultant at SAP Labs** and an **SAP BTP Developer at Infosys**, this project reflects how domain knowledge from SAP supply chain modules can be extended with AI/ML capabilities — the same vision that drives **SAP Joule**, **SAP AI Core**, and intelligent automation on **SAP Business Technology Platform (BTP)**.

---

## Tech Stack

- Python 3.x
- pandas, numpy
- matplotlib, seaborn
- scikit-learn

---

## Author

**Sramana Ghosh**  
SAP Techno-Functional Consultant | SAP BTP Developer | MS in Data Science & AI  
[LinkedIn](https://www.linkedin.com/in/sramana-ghosh1/) | [GitHub](https://github.com/sramanaghosh)
