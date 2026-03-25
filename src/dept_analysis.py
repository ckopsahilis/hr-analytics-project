import sqlite3
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def plot_attrition_by_department(db_path):
    conn = sqlite3.connect(db_path)
    
    # Query to calculate attrition rate per department for Juniors (JobLevel 1 & 2)
    query = """
    SELECT 
        e.Department,
        SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS AttritionRate,
        COUNT(*) as TotalJuniors
    FROM Employee_Core e
    JOIN Job_Details j ON e.EmployeeNumber = j.EmployeeNumber
    WHERE j.JobLevel IN (1, 2)
    GROUP BY e.Department
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # Plotting
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(data=df, x='Department', y='AttritionRate', palette='viridis')
    plt.title('Junior Employee Attrition Rate by Department', fontsize=14, pad=15)
    plt.ylabel('Attrition Rate (%)')
    plt.xlabel('Department')
    plt.ylim(0, max(df['AttritionRate']) + 10) # Add some headroom
    
    # Add percentage labels on top of bars
    for p in ax.patches:
        ax.annotate(f'{p.get_height():.1f}%', 
                    (p.get_x() + p.get_width() / 2., p.get_height()), 
                    ha='center', va='center', 
                    xytext=(0, 9), 
                    textcoords='offset points')
    
    # Save output to plots folder
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    plots_dir = os.path.join(project_root, 'plots')
    os.makedirs(plots_dir, exist_ok=True)
    
    output_path = os.path.join(plots_dir, 'attrition_by_department.png')
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    print(f"Department attrition plot successfully saved to: {output_path}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    db_file = os.path.join(project_root, 'data', 'hr_analytics.db')
    
    plot_attrition_by_department(db_file)
