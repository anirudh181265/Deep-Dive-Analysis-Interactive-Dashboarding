import pandas as pd
import numpy as np

def load_data(filepath):
    """
    Loads the sales dataset from a CSV file.
    
    Parameters:
    filepath (str): The path to the CSV file.
    
    Returns:
    pd.DataFrame: Loaded raw dataset.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Data loaded successfully from {filepath}. Shape: {df.shape}")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def clean_data(df):
    """
    Cleans the raw sales dataset.
    - Removes duplicate rows
    - Fills missing values in categorical and numerical columns
    - Converts 'Order Date' to datetime format
    - Sorts the dataset by 'Order Date'
    
    Parameters:
    df (pd.DataFrame): Raw sales DataFrame.
    
    Returns:
    pd.DataFrame: Cleaned sales DataFrame.
    """
    if df is None:
        return None
    
    # Copy DataFrame to avoid modifying original copy
    df_cleaned = df.copy()
    
    # 1. Remove duplicate rows
    duplicates_count = df_cleaned.duplicated().sum()
    if duplicates_count > 0:
        df_cleaned = df_cleaned.drop_duplicates()
        print(f"Removed {duplicates_count} duplicate rows.")
    else:
        print("No duplicate rows found.")
        
    # 2. Convert 'Order Date' column to datetime
    if 'Order Date' in df_cleaned.columns:
        df_cleaned['Order Date'] = pd.to_datetime(df_cleaned['Order Date'])
        print("Converted 'Order Date' column to datetime format.")
        
    # 3. Handle missing values
    # Fill categorical columns with 'Unknown'
    categorical_cols = df_cleaned.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        missing_count = df_cleaned[col].isnull().sum()
        if missing_count > 0:
            df_cleaned[col] = df_cleaned[col].fillna("Unknown")
            print(f"Filled {missing_count} missing values in categorical column '{col}' with 'Unknown'.")
            
    # Fill numerical columns (e.g., Sales, Profit, Quantity, Discount) with appropriate defaults
    numerical_cols = df_cleaned.select_dtypes(include=[np.number]).columns
    for col in numerical_cols:
        missing_count = df_cleaned[col].isnull().sum()
        if missing_count > 0:
            # For this project, we can default missing profit to 0.0 or calculate it. Let's fill with 0.0.
            df_cleaned[col] = df_cleaned[col].fillna(0.0)
            print(f"Filled {missing_count} missing values in numerical column '{col}' with 0.0.")
            
    # 4. Sort data chronologically
    if 'Order Date' in df_cleaned.columns:
        df_cleaned = df_cleaned.sort_values(by='Order Date').reset_index(drop=True)
        print("Sorted data chronologically by Order Date.")
        
    return df_cleaned

if __name__ == "__main__":
    # Test loading and cleaning
    raw_df = load_data(r"c:\Users\Anirudh Varanasi\Desktop\Deep-Dive-Analysis-Interactive-Dashboarding\data\sales_data.csv")
    if raw_df is not None:
        cleaned_df = clean_data(raw_df)
        print(f"Cleaned dataset shape: {cleaned_df.shape}")
