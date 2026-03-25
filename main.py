import os
from src.etl import run_etl
from src.analysis import run_sql_analysis
from src.visualization import plot_junior_engagement_heatmap
from src.dept_analysis import plot_attrition_by_department
from src.attrition_factors import plot_junior_attrition_factors

def main():
    project_root = os.path.dirname(os.path.abspath(__file__))
    
    # Updated paths relative to the new data folder
    csv_file = os.path.join(project_root, 'data', 'WA_Fn-UseC_-HR-Employee-Attrition.csv')
    db_file = os.path.join(project_root, 'data', 'hr_analytics.db')

    print("--- Running Data Engineering (ETL) ---")
    run_etl(csv_file, db_file)

    print("\n--- Running SQL Analysis ---")
    run_sql_analysis(db_file)

    print("\n--- Generating Visualizations ---")
    plot_junior_engagement_heatmap(db_file)
    plot_attrition_by_department(db_file)
    plot_junior_attrition_factors(db_file)
    
    print("\nPipeline execution complete! Check the 'plots/' directory for outputs.")

if __name__ == "__main__":
    main()
