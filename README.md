# Deep-Dive-Analysis-Interactive-Dashboarding

📊 **Deep-Dive-Analysis-Interactive-Dashboarding** is a beginner-friendly data analysis and interactive dashboard application designed as a Python data analyst internship submission.

This project outlines a complete data workflow: loading raw sales transaction data, performing automated cleaning and preprocessing, calculating vital business performance metrics, exporting generated analytical charts, and hosting an interactive web dashboard for business stakeholders.

---

## 📁 Project Structure

The project has been carefully organized using clean software development directory structures:

```text
Deep-Dive-Analysis-Interactive-Dashboarding/
│
├── data/
│   ├── sales_data.csv            # Raw generated sales transaction data
│   └── cleaned_sales_data.csv    # Automatically cleaned dataset output
│
├── src/
│   ├── data_cleaning.py          # Data ingestion, deduplication, and parsing
│   ├── kpi.py                    # Formulated KPI metrics calculations
│   └── visualization.py          # Standardized plotting routines (matplotlib/seaborn)
│
├── dashboard/
│   └── app.py                    # Streamlit interactive dashboard code
│
├── notebooks/
│   └── analysis.ipynb            # Step-by-step Jupyter analysis walkthrough
│
├── reports/                      # Static chart image reports exported by pipeline
│   ├── correlation_heatmap.png
│   ├── monthly_sales_trend.png
│   ├── sales_by_category.png
│   └── sales_by_region.png
│
├── main.py                       # Automated execution entrypoint
├── requirements.txt              # Project package dependencies
├── .gitignore                    # Python file exclusions for Git
└── README.md                     # Documentation
```

---

## ✨ Features

- **Automated Data Cleaning**: Detects and eliminates duplicate records, standardizes dates, and automatically imputes missing data.
- **Business KPI Metrics**: Computes key business benchmarks including Total Sales, Total Profit, Total Orders, Average Sales value per transaction, and Total Unique Customers.
- **Production-Ready Visualizations**: Outputs high-definition data charts (Sales by Category Bar Chart, Regional Pie Chart, Chronological Trend Line Chart, and Correlation Heatmap).
- **Interactive Web App**: A responsive Streamlit dashboard featuring filter bars (date range, regions, segments), KPI metric boards, embedded analytical plots, and a raw data explorer with CSV download functionality.
- **Step-by-Step Jupyter Walkthrough**: A guided notebook demonstrating pandas commands, data visualizations, and conclusions suitable for beginners.

---

## 🛠️ Installation

Ensure you have Python 3.8 or higher installed on your system. Follow these steps to set up the project environment:

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/anirudh181265/Deep-Dive-Analysis-Interactive-Dashboarding.git
   cd Deep-Dive-Analysis-Interactive-Dashboarding
   ```

2. **Set up a Virtual Environment** (Optional but Recommended):
   ```bash
   python -m venv venv
   # Activate on Windows:
   venv\Scripts\activate
   # Activate on macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 How to Run

The project offers multiple ways to run the data pipeline and dashboards.

### 1. Run the Data Pipeline CLI (`main.py`)
Executes the data cleaning script, logs calculated KPIs in the terminal, and exports standard visual charts to the `reports/` folder.
```bash
python main.py
```

### 2. Launch the Streamlit Dashboard
Launches the interactive dashboard in your browser.
```bash
streamlit run dashboard/app.py
```

### 3. Open the Jupyter Notebook
Opens the analysis notebook for interactive step-by-step execution.
```bash
jupyter notebook notebooks/analysis.ipynb
```

---

## 📈 Analysis & Metric Details

### Key Performance Indicators (KPIs) Formulas
- **Total Sales**: $\sum (\text{Sales})$
- **Total Profit**: $\sum (\text{Profit})$
- **Total Orders**: $\text{Count of Unique Order IDs}$
- **Average Sales**: $\text{Mean of } (\text{Sales grouped by Order ID})$
- **Total Customers**: $\text{Count of Unique Customer IDs}$
