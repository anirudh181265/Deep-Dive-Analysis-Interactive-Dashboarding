import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Set the style for all charts
sns.set_theme(style="whitegrid")
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.autolayout'] = True

def plot_sales_by_category(df):
    """
    Creates a bar chart of Sales by Category.
    
    Parameters:
    df (pd.DataFrame): Cleaned sales DataFrame.
    
    Returns:
    matplotlib.figure.Figure: The bar chart figure.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # Calculate sales by category
    category_sales = df.groupby('Category')['Sales'].sum().reset_index()
    category_sales = category_sales.sort_values(by='Sales', ascending=False)
    
    # Draw plot
    sns.barplot(
        data=category_sales,
        x='Category',
        y='Sales',
        hue='Category',
        palette='viridis',
        ax=ax,
        legend=False
    )
    
    # Titles and formatting
    ax.set_title('Total Sales by Product Category', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Product Category', fontsize=11)
    ax.set_ylabel('Total Sales ($)', fontsize=11)
    
    # Format Y axis labels with thousands separator
    ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,}".format(int(x))))
    
    # Add values on top of bars
    for p in ax.patches:
        height = p.get_height()
        ax.annotate(f"${height:,.2f}",
                    (p.get_x() + p.get_width() / 2., height),
                    ha='center', va='bottom',
                    fontsize=9, color='black',
                    xytext=(0, 3),
                    textcoords='offset points')
                    
    return fig

def plot_sales_by_region(df):
    """
    Creates a pie chart showing Sales distribution by Region.
    
    Parameters:
    df (pd.DataFrame): Cleaned sales DataFrame.
    
    Returns:
    matplotlib.figure.Figure: The pie chart figure.
    """
    fig, ax = plt.subplots(figsize=(6, 6))
    
    # Calculate sales by region
    region_sales = df.groupby('Region')['Sales'].sum()
    
    # Colors for the pie slices
    colors = sns.color_palette('pastel')[0:len(region_sales)]
    
    # Draw plot
    ax.pie(
        region_sales,
        labels=region_sales.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=colors,
        wedgeprops={'edgecolor': 'white', 'linewidth': 1.5, 'antialiased': True}
    )
    
    ax.set_title('Sales Distribution by Region', fontsize=14, fontweight='bold', pad=15)
    
    return fig

def plot_monthly_sales_trend(df):
    """
    Creates a line chart showing Monthly Sales trend.
    
    Parameters:
    df (pd.DataFrame): Cleaned sales DataFrame.
    
    Returns:
    matplotlib.figure.Figure: The line chart figure.
    """
    fig, ax = plt.subplots(figsize=(10, 5))
    
    # Create Year-Month column for grouping
    df_trend = df.copy()
    df_trend['Year-Month'] = df_trend['Order Date'].dt.to_period('M')
    
    # Calculate monthly sales
    monthly_sales = df_trend.groupby('Year-Month')['Sales'].sum().reset_index()
    monthly_sales['Year-Month'] = monthly_sales['Year-Month'].dt.to_timestamp()
    
    # Draw plot
    sns.lineplot(
        data=monthly_sales,
        x='Year-Month',
        y='Sales',
        marker='o',
        linewidth=2.5,
        color='#1f77b4',
        ax=ax
    )
    
    # Customizing labels and ticks
    ax.set_title('Monthly Sales Trend', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Order Date (Month-Year)', fontsize=11)
    ax.set_ylabel('Total Sales ($)', fontsize=11)
    ax.get_yaxis().set_major_formatter(plt.FuncFormatter(lambda x, loc: "{:,}".format(int(x))))
    
    # Rotate x-axis dates for better readability
    plt.xticks(rotation=45)
    
    return fig

def plot_correlation_heatmap(df):
    """
    Creates a correlation heatmap of numerical features.
    
    Parameters:
    df (pd.DataFrame): Cleaned sales DataFrame.
    
    Returns:
    matplotlib.figure.Figure: The heatmap figure.
    """
    fig, ax = plt.subplots(figsize=(6, 5))
    
    # Select numerical features for correlation
    numerical_df = df[['Sales', 'Quantity', 'Discount', 'Profit']]
    corr_matrix = numerical_df.corr()
    
    # Draw plot
    sns.heatmap(
        corr_matrix,
        annot=True,
        cmap='coolwarm',
        fmt=".2f",
        linewidths=.5,
        square=True,
        ax=ax,
        cbar_kws={"shrink": .8}
    )
    
    ax.set_title('Correlation Matrix of Key Metrics', fontsize=14, fontweight='bold', pad=15)
    
    return fig
