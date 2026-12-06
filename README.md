# HR Analytics & Employee Attrition Analysis

## About the Project

Employee attrition is a common challenge for organizations. Understanding why employees leave can help HR teams make better decisions and improve employee retention.

In this project, I worked with an HR employee dataset to explore attrition patterns, identify important workforce trends, and understand which factors are associated with employees leaving an organization.

I used Python, SQL, Power BI, and Machine Learning to take the project from initial data analysis to business insights and predictive modelling.

## What I Wanted to Achieve

- Understand the overall employee attrition rate.
- Find out which departments and job roles experience higher attrition.
- Explore how salary, overtime, job satisfaction, and work-life balance relate to attrition.
- Build machine learning models to identify employees who may be at risk of leaving.
- Create an interactive Power BI dashboard to present the findings clearly.

## Tools and Technologies

- **Python:** Data cleaning, analysis, and machine learning.
- **SQL (MySQL):** Data exploration and business queries.
- **Power BI:** Dashboard development and KPI reporting.
- **Pandas and NumPy:** Data manipulation.
- **Matplotlib and Seaborn:** Data visualization.
- **Scikit-learn:** Machine learning and model evaluation.
- **SHAP:** Understanding model predictions.
- **Git and GitHub:** Project management and version control.

## Dataset at a Glance

The project uses the IBM HR Analytics Employee Attrition dataset.

| Description | Count |
|---|---:|
| Total Employees | 1,470 |
| Employees Who Left | 237 |
| Employees Who Stayed | 1,233 |
| Overall Attrition Rate | 16.12% |
| Original Features | 35 |

## How I Approached the Project

I completed the analysis in the following stages:

1. Explored the dataset and checked its quality.
2. Cleaned and prepared the data for analysis.
3. Performed exploratory data analysis (EDA).
4. Used statistical tests to examine relationships between employee attributes and attrition.
5. Analyzed workforce trends using SQL.
6. Segmented employees based on attrition risk.
7. Trained and compared multiple machine learning models.
8. Evaluated model performance and optimized the prediction threshold.
9. Used SHAP to understand which features influenced model predictions.
10. Built an interactive Power BI dashboard.
11. Prepared reports highlighting the key business findings.

## Machine Learning Approach

I experimented with three classification algorithms:

- Logistic Regression
- Random Forest
- Gradient Boosting

After comparing their performance, I selected Random Forest and optimized its classification threshold.

### Random Forest – Final Test Results

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 84.01% |
| Precision | 50.00% |
| Recall | 53.19% |
| F1 Score | 0.5155 |

The model helps identify potential attrition risks based on historical employee data. Its predictions are not guarantees that an employee will leave, and the model has limitations in identifying all employees who actually leave.

## What I Found

Some interesting patterns emerged during the analysis:

- The overall employee attrition rate was 16.12%.
- Employees working overtime had a higher observed attrition rate.
- Younger employee groups showed relatively higher attrition.
- Employees in lower monthly income groups had higher observed attrition rates.
- Job satisfaction and work-life balance were useful factors to examine when understanding employee attrition.

These findings show associations in the dataset; they do not establish that any single factor causes employees to leave.

## Project Folder Structure

| Folder | Contents |
|---|---|
| `Dataset/` | Original employee dataset |
| `Model/` | Trained models and model metadata |
| `PowerBI/` | Power BI dashboard |
| `Python/` | Python scripts and analysis outputs |
| `Reports/` | Business reports, KPIs, and visualizations |
| `SQL/` | SQL queries used for analysis |

## Final Thoughts

Working on this project gave me practical experience in handling a complete data analytics workflow, from exploring raw data to presenting findings through dashboards and reports.

It also helped me understand how Python, SQL, Power BI, and machine learning can work together to solve a real-world business problem.

## About Me

**Thalla Jaswanth**

B.Tech in Civil Engineering – NIT Warangal

Interested in Data Analytics, Business Intelligence, and solving business problems through data.

**GitHub:** [Jaswanth998](https://github.com/Jaswanth998)
