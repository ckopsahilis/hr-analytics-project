import sqlite3
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def plot_junior_attrition_factors(db_path):
    conn = sqlite3.connect(db_path)
    
    # Query to get data for both income and work-life balance plots for Juniors
    query = """
    SELECT 
        e.Attrition,
        j.MonthlyIncome,
        em.WorkLifeBalance
    FROM Employee_Core e
    JOIN Job_Details j ON e.EmployeeNumber = j.EmployeeNumber
    JOIN Engagement_Metrics em ON e.EmployeeNumber = em.EmployeeNumber
    WHERE j.JobLevel IN (1, 2)
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # Setup directories
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    plots_dir = os.path.join(project_root, 'plots')
    os.makedirs(plots_dir, exist_ok=True)
    
    # --- 1. The Income Gap Boxplot ---
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x='Attrition', y='MonthlyIncome', palette='Set2')
    plt.title('Monthly Income Gap for Juniors: Stayed vs Left', fontsize=14, pad=15)
    plt.xlabel('Attrition')
    plt.ylabel('Monthly Income ($)')
    plt.tight_layout()
    
    income_output_path = os.path.join(plots_dir, 'junior_income_gap.png')
    plt.savefig(income_output_path, dpi=300)
    print(f"Income gap boxplot saved to: {income_output_path}")
    
    # --- 2. The Work-Life Balance Factor Countplot ---
    plt.figure(figsize=(8, 6))
    sns.countplot(data=df, x='WorkLifeBalance', hue='Attrition', palette='Set2')
    plt.title('Work-Life Balance Scores for Juniors by Attrition', fontsize=14, pad=15)
    plt.xlabel('Work-Life Balance Score (1=Bad, 4=Best)')
    plt.ylabel('Number of Employees')
    plt.legend(title='Attrition')
    plt.tight_layout()
    
    wlb_output_path = os.path.join(plots_dir, 'junior_wlb_factor.png')
    plt.savefig(wlb_output_path, dpi=300)
    print(f"Work-Life Balance countplot saved to: {wlb_output_path}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    db_file = os.path.join(project_root, 'data', 'hr_analytics.db')
    
    plot_junior_attrition_factors(db_file)
