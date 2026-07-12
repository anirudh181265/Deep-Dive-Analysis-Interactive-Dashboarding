import pandas as pd

def calculate_kpis(df):
    """
    Calculates Key Performance Indicators (KPIs) from the cleaned sales DataFrame.
    
    Parameters:
    df (pd.DataFrame): Cleaned sales DataFrame.
    
    Returns:
    dict: A dictionary containing the calculated KPIs:
          - total_sales: Sum of sales.
          - total_profit: Sum of profit.
          - total_orders: Count of unique Order IDs.
          - average_sales: Average sales value per order.
          - total_customers: Count of unique Customer IDs.
    """
    if df is None or df.empty:
        return {
            "total_sales": 0.0,
            "total_profit": 0.0,
            "total_orders": 0,
            "average_sales": 0.0,
            "total_customers": 0
        }
        
    total_sales = float(df['Sales'].sum())
    total_profit = float(df['Profit'].sum())
    
    # Unique orders count
    total_orders = int(df['Order ID'].nunique())
    
    # Average sales per order
    # First group by Order ID to find the value of each order, then average them
    order_sales = df.groupby('Order ID')['Sales'].sum()
    average_sales = float(order_sales.mean()) if not order_sales.empty else 0.0
    
    # Unique customers count
    total_customers = int(df['Customer ID'].nunique())
    
    kpis = {
        "total_sales": round(total_sales, 2),
        "total_profit": round(total_profit, 2),
        "total_orders": total_orders,
        "average_sales": round(average_sales, 2),
        "total_customers": total_customers
    }
    
    return kpis

if __name__ == "__main__":
    # Test file execution
    from data_cleaning import load_data, clean_data
    raw_df = load_data(r"c:\Users\Anirudh Varanasi\Desktop\Deep-Dive-Analysis-Interactive-Dashboarding\data\sales_data.csv")
    cleaned_df = clean_data(raw_df)
    kpis = calculate_kpis(cleaned_df)
    print("Calculated KPIs:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")
