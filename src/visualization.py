import pandas as pd
import sqlite3
import seaborn as sns
import matplotlib.pyplot as plt
import os

def plot_junior_engagement_heatmap(db_path):
    conn = sqlite3.connect(db_path)
    
    # Query to get engagement metrics for 'Junior' employees (JobLevel 1 or 2)
    query = """
    SELECT 
        e.EnvironmentSatisfaction,
        e.JobInvolvement,
        e.JobSatisfaction,
        e.RelationshipSatisfaction,
        e.WorkLifeBalance,
        CASE WHEN c.Attrition = 'Yes' THEN 1 ELSE 0 END as Attrition_Numeric
    FROM Engagement_Metrics e
    JOIN Job_Details j ON e.EmployeeNumber = j.EmployeeNumber
    JOIN Employee_Core c ON c.EmployeeNumber = e.EmployeeNumber
    WHERE j.JobLevel IN (1, 2)
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    # Calculate correlation matrix
    corr = df.corr()
    
    # Plotting
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt=".2f", linewidths=0.5)
    plt.title('Correlation Heatmap of Engagement Metrics\n(Junior Employees: Job Level 1 & 2)', fontsize=14, pad=15)
    
    # Ensure y-axis labels are horizontal and easy to read
    plt.yticks(rotation=0)
    
    # Save output to a visualization folder
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    plots_dir = os.path.join(project_root, 'plots')
    os.makedirs(plots_dir, exist_ok=True)
    
    output_path = os.path.join(plots_dir, 'junior_engagement_heatmap.png')
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    print(f"Heatmap successfully saved to: {output_path}")
    
    # plt.show() # Uncomment if you want to display the plot interactively

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    db_file = os.path.join(project_root, 'data', 'hr_analytics.db')
    
    plot_junior_engagement_heatmap(db_file)
