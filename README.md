# Relational HR Analytics: Entry-Level Attrition Pipeline

## Project Overview
**Relational HR Analytics** is a strategic HR analytics tool built to identify and remediate "The Junior Leak"—the persistent attrition of early-career talent (defined as Job Levels 1 and 2). This project equips HR leadership with actionable, data-driven intelligence to pinpoint retention drivers. By utilizing a modular Python pipeline and a relational SQL backend, it systematically transforms raw employment data into automated visual reports, helping organizations safeguard their crucial investments in junior personnel.

## Dataset
The data fueling this pipeline is the [IBM HR Analytics Attrition Dataset](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset), obtained directly from Kaggle.

## Technical Stack
- **Python**: Core execution logic and pipeline orchestration
- **Pandas**: Data Engineering and ETL logic
- **SQLite3**: Relational Database Management
- **Seaborn & Matplotlib**: Statistical Data Visualization

## Data Engineering & Schema
To ensure scalability and logical decoupling, the project’s data engineering pipeline transforms a single, flat CSV file from Kaggle into a strictly normalized, 3-table SQLite relational database (`hr_analytics.db`):

1. **Employee_Core**: Contains immutable foundational traits and demographics (e.g., Age, Department, MaritalStatus).
2. **Job_Details**: Captures dynamic professional data (e.g., JobLevel, MonthlyIncome, Tenure).
3. **Engagement_Metrics**: Tracks subjective survey scores relating to ongoing workplace satisfaction and training data. 

## Key Business Findings
*For more information, a full breakdown of these metrics, and the complete case study, check out the blog post: **[The Junior Leak: Deep-Dive Insights](https://spring-goldenrod-4b3.notion.site/The-Junior-Leak-Why-Early-Career-Talent-is-Quitting-and-How-to-Stop-It-32e45cba4def80ffa994eaf5cff10458)**.*

### The $1,200 Median Income Gap
Junior employees who exit consistently sit at a significantly lower median income compared to those who stay. We observe a stark ~$1,200 gap in median monthly income, exposing a critical "survival wage" threshold that should be addressed via structural compensation reviews for entry-level roles.

### Departmental Risk (Sales)
The Sales Department currently serves as the highest attrition driver for junior talent. This signals an urgent need for targeted management interventions—perhaps surrounding workload pacing, quota pressure, or specialized onboarding frameworks within that distinctive business unit.

### Environment vs. Work-Life Balance
Correlation analytics confirm that `EnvironmentSatisfaction` and `JobInvolvement` act as the strongest predictors of junior cohort retention. Fostering a supportive workplace culture and purposefully involving junior staff in meaningful tasks actually outperforms the impact of pure Work-Life Balance scores.

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.