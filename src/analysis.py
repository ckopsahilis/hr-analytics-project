import sqlite3
import pandas as pd
import os

def run_sql_analysis(db_path):
    conn = sqlite3.connect(db_path)
    
    query = """
    SELECT 
        CASE 
            WHEN j.JobLevel IN (1, 2) THEN 'Junior (Level 1-2)'
            ELSE 'Senior (Level 3+)' 
        END AS SeniorityLevel,
        COUNT(*) AS EmployeeCount,
        ROUND(AVG(j.MonthlyIncome), 2) AS AverageMonthlyIncome,
        ROUND(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS AttritionRatePercent
    FROM Job_Details j
    JOIN Employee_Core e ON j.EmployeeNumber = e.EmployeeNumber
    GROUP BY SeniorityLevel;
    """
    
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    print("--- SQL Analysis Results ---")
    print(df.to_string(index=False))
    print("-" * 28)
    return df

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    db_file = os.path.join(project_root, 'data', 'hr_analytics.db')
    
    run_sql_analysis(db_file)
