import os
import sys
import pandas as pd

# Add the project root to sys.path to ensure modules can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data_cleaning import load_data, clean_data
from src.kpi import calculate_kpis
from src.visualization import (
    plot_sales_by_category,
    plot_sales_by_region,
    plot_monthly_sales_trend,
    plot_correlation_heatmap
)

def run_pipeline():
    print("=" * 60)
    print("   DEEP-DIVE ANALYSIS INTERNSHIP PROJECT PIPELINE")
    print("=" * 60)
    
    # Define file paths
    raw_data_path = os.path.join("data", "sales_data.csv")
    cleaned_data_path = os.path.join("data", "cleaned_sales_data.csv")
    reports_dir = "reports"
    
    # Create reports directory if it doesn't exist
    os.makedirs(reports_dir, exist_ok=True)
    
    # 1. Load Data
    print("\n--- Step 1: Loading Data ---")
    df_raw = load_data(raw_data_path)
    if df_raw is None:
        print("Pipeline execution failed: Raw data could not be loaded.")
        return
        
    # 2. Clean Data
    print("\n--- Step 2: Cleaning Data ---")
    df_cleaned = clean_data(df_raw)
    
    # Save cleaned data
    df_cleaned.to_csv(cleaned_data_path, index=False)
    print(f"Saved cleaned dataset to: {cleaned_data_path}")
    
    # 3. Calculate KPIs
    print("\n--- Step 3: Calculating KPIs ---")
    kpis = calculate_kpis(df_cleaned)
    print("-" * 40)
    print(f"  Total Sales:         ${kpis['total_sales']:,.2f}")
    print(f"  Total Profit:        ${kpis['total_profit']:,.2f}")
    print(f"  Total Orders:        {kpis['total_orders']:,}")
    print(f"  Average Sales/Order: ${kpis['average_sales']:,.2f}")
    print(f"  Total Customers:     {kpis['total_customers']:,}")
    print("-" * 40)
    
    # 4. Perform Simple Analysis
    print("\n--- Step 4: Sales Analysis Highlights ---")
    
    # Sales by Category
    category_sales = df_cleaned.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    print("\nSales by Category:")
    for cat, val in category_sales.items():
        print(f"  - {cat}: ${val:,.2f}")
        
    # Sales by Region
    region_sales = df_cleaned.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    print("\nSales by Region:")
    for reg, val in region_sales.items():
        print(f"  - {reg}: ${val:,.2f}")
        
    # Top 5 Products
    top_products = df_cleaned.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(5)
    print("\nTop 5 Products by Sales:")
    for idx, (prod, val) in enumerate(top_products.items(), 1):
        print(f"  {idx}. {prod[:40]}... (${val:,.2f})")
        
    # 5. Generate and Save Visualizations
    print("\n--- Step 5: Generating and Saving Visualizations ---")
    
    # Category Bar Chart
    fig_cat = plot_sales_by_category(df_cleaned)
    fig_cat.savefig(os.path.join(reports_dir, "sales_by_category.png"), dpi=300, bbox_inches='tight')
    print(f"Saved sales_by_category.png to '{reports_dir}'")
    
    # Region Pie Chart
    fig_reg = plot_sales_by_region(df_cleaned)
    fig_reg.savefig(os.path.join(reports_dir, "sales_by_region.png"), dpi=300, bbox_inches='tight')
    print(f"Saved sales_by_region.png to '{reports_dir}'")
    
    # Monthly Trend Line Chart
    fig_trend = plot_monthly_sales_trend(df_cleaned)
    fig_trend.savefig(os.path.join(reports_dir, "monthly_sales_trend.png"), dpi=300, bbox_inches='tight')
    print(f"Saved monthly_sales_trend.png to '{reports_dir}'")
    
    # Correlation Heatmap
    fig_heat = plot_correlation_heatmap(df_cleaned)
    fig_heat.savefig(os.path.join(reports_dir, "correlation_heatmap.png"), dpi=300, bbox_inches='tight')
    print(f"Saved correlation_heatmap.png to '{reports_dir}'")
    
    print("\n" + "=" * 60)
    print("   PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    run_pipeline()
