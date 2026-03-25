import pandas as pd
import sqlite3
import os

def run_etl(csv_path, db_path):
    # 1. Extract
    print(f"Loading data from {csv_path}...")
    try:
        df = pd.read_csv(csv_path)
    except FileNotFoundError:
        print(f"Error: The file {csv_path} was not found. Please ensure it exists.")
        return
    except Exception as e:
        print(f"An unexpected error occurred while reading the CSV: {e}")
        return
    
    # Clean up column names if needed, but they look fine.
    
    # 2. Transform: Normalize into 3 tables
    print("Normalizing data into 3 tables...")
    
    employee_core_cols = [
        'EmployeeNumber', 'Age', 'Attrition', 'Gender', 'MaritalStatus', 
        'Education', 'EducationField', 'Department', 'DistanceFromHome', 
        'BusinessTravel', 'Over18'
    ]
    employee_core_df = df[employee_core_cols].copy()
    
    job_details_cols = [
        'EmployeeNumber', 'JobRole', 'JobLevel', 'MonthlyIncome', 
        'DailyRate', 'HourlyRate', 'MonthlyRate', 'NumCompaniesWorked', 
        'PercentSalaryHike', 'StandardHours', 'StockOptionLevel', 
        'TotalWorkingYears', 'YearsAtCompany', 'YearsInCurrentRole', 
        'YearsSinceLastPromotion', 'YearsWithCurrManager', 'OverTime'
    ]
    job_details_df = df[job_details_cols].copy()
    
    engagement_cols = [
        'EmployeeNumber', 'EnvironmentSatisfaction', 'JobInvolvement', 
        'JobSatisfaction', 'RelationshipSatisfaction', 'PerformanceRating', 
        'WorkLifeBalance', 'TrainingTimesLastYear'
    ]
    engagement_df = df[engagement_cols].copy()
    
    # 3. Load
    print(f"Loading data into SQLite DB at {db_path}...")
    try:
        with sqlite3.connect(db_path) as conn:
            employee_core_df.to_sql('Employee_Core', conn, if_exists='replace', index=False)
            job_details_df.to_sql('Job_Details', conn, if_exists='replace', index=False)
            engagement_df.to_sql('Engagement_Metrics', conn, if_exists='replace', index=False)
        print("ETL Process completed successfully!")
    except Exception as e:
        print(f"An error occurred during database loading: {e}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    
    csv_file = os.path.join(project_root, 'data', 'WA_Fn-UseC_-HR-Employee-Attrition.csv')
    db_file = os.path.join(project_root, 'data', 'hr_analytics.db')
    
    run_etl(csv_file, db_file)
