import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import os

def load_and_clean_data(file_path):
    """Loads the CSV and fixes headers and data types."""
    # Skip the first row because the real headers are on row 1
    df = pd.read_csv(file_path, skiprows=1)
    
    # Standardizing column names for easy coding
    df.columns = [
        'Channel_Group', 'Date_Hour', 'Users', 'Sessions', 
        'Engaged_Sessions', 'Avg_Engagement_Time', 'Engagement_Rate', 
        'Engaged_Sessions_Per_User', 'Events_Per_Session', 'Engagement_Time'
    ]
    
    # Convert 'Date_Hour' to a proper datetime object
    df['Date_Hour'] = pd.to_datetime(df['Date_Hour'], format='%Y%m%d%H')
    
    # Extract 'Hour' for time-based analysis
    df['Hour'] = df['Date_Hour'].dt.hour
    
    return df

def create_visualizations(df, output_dir):
    """Generates individual analysis charts."""
    sns.set_theme(style="whitegrid")

    # 1. Traffic Volume Chart
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Channel_Group', y='Users', data=df, estimator=sum, palette='viridis')
    plt.title('Total Traffic Volume by Channel', fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'traffic_volume.png'))
    plt.close()

    # 2. Peak Traffic Heatmap
    pivot = df.pivot_table(index='Channel_Group', columns='Hour', values='Sessions', aggfunc='sum')
    plt.figure(figsize=(14, 8))
    sns.heatmap(pivot, cmap='YlGnBu', cbar_kws={'label': 'Total Sessions'})
    plt.title('Website Traffic Intensity (Channel vs. Hour)', fontsize=16)
    plt.xlabel('Hour of the Day (0-23)')
    plt.ylabel('Marketing Channel')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'traffic_heatmap.png'))
    plt.close()

    # 3. Engagement Quality Boxplot
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Channel_Group', y='Engagement_Rate', data=df, palette='Set2')
    plt.title('Engagement Rate Quality by Channel', fontsize=14)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'engagement_quality.png'))
    plt.close()

def create_combined_dashboard(df, output_dir):
    """Generates a high-resolution 4-panel executive summary dashboard."""
    sns.set_theme(style="white")
    
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))
    fig.suptitle('Website Performance: Executive Analysis Dashboard', fontsize=24, fontweight='bold', y=0.96)

    # 1. Traffic Volume (Top Left)
    sns.barplot(x='Channel_Group', y='Users', data=df, estimator=sum, ax=axes[0,0], palette='viridis')
    axes[0,0].set_title('User Acquisition by Channel', fontsize=15, pad=10)
    axes[0,0].tick_params(axis='x', rotation=30)

    # 2. Engagement Quality (Top Right)
    sns.boxplot(x='Channel_Group', y='Engagement_Rate', data=df, ax=axes[0,1], palette='Set2')
    axes[0,1].set_title('Engagement Rate Quality Distribution', fontsize=15, pad=10)
    axes[0,1].tick_params(axis='x', rotation=30)

    # 3. Peak Hours Trend (Bottom Left)
    hourly_traffic = df.groupby('Hour')['Sessions'].sum().reset_index()
    sns.lineplot(x='Hour', y='Sessions', data=hourly_traffic, ax=axes[1,0], color='dodgerblue', marker='o', linewidth=2.5)
    axes[1,0].set_title('Hourly Traffic Trends (Peak Hours)', fontsize=15, pad=10)
    axes[1,0].set_xticks(range(0, 24))

    # 4. Intensity Heatmap (Bottom Right)
    pivot = df.pivot_table(index='Channel_Group', columns='Hour', values='Sessions', aggfunc='sum')
    sns.heatmap(pivot, cmap='YlGnBu', ax=axes[1,1], cbar_kws={'label': 'Sessions'})
    axes[1,1].set_title('Traffic Density Heatmap', fontsize=15, pad=10)

    plt.tight_layout(rect=[0, 0.03, 1, 0.92])
    plt.savefig(os.path.join(output_dir, 'executive_dashboard.png'), dpi=300)
    plt.close()

def main():
    print("🚀 Initializing Website Analysis...")
    
    # Automatically locate the script folder
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, 'data-export (1).csv') 
    output_dir = os.path.join(script_dir, 'output')

    # Create output folder if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created output folder at: {output_dir}")

    try:
        # 1. Process Data
        df = load_and_clean_data(data_path)
        print("✅ Data Loaded and Cleaned successfully.")
        
        # 2. Run Individual Visuals
        create_visualizations(df, output_dir)
        
        # 3. Run Executive Dashboard
        create_combined_dashboard(df, output_dir)
        
        print(f"📊 Dashboard generated! Check the folder: {output_dir}")
        print("💡 Pro-tip: Use 'executive_dashboard.png' for your LinkedIn post!")
        
    except FileNotFoundError:
        print(f"❌ Error: Could not find 'data-export (1).csv'.")
        print(f"Please ensure your CSV file is inside: {script_dir}")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()