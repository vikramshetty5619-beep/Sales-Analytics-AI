📊 Sales Analytics and AI Report Generator

1. Overview

Sales Analytics and AI Report Generator is a Python-based intelligent application that analyzes monthly sales data using mathematical and statistical methods and generates AI-assisted business insights.

The application helps users understand sales trends, growth rates, statistical measures, and future sales expectations through an interactive dashboard.

2. Problem Statement

Businesses generate sales data every month, but manually analyzing this data can be time-consuming.

This project provides an intelligent application that:

- Analyzes monthly sales data
- Calculates important statistical measures
- Visualizes sales trends
- Identifies growth and decline
- Predicts the next month's sales
- Generates an AI-based sales report

3. Key Features

- CSV file upload
- Sales data validation
- Total and average sales
- Mean and median calculation
- Variance and standard deviation
- Monthly growth rate
- Three-month moving average
- Sales trend visualization
- Growth-rate visualization
- Next-month sales prediction
- Sales alerts
- Gemini AI-generated sales report

4. Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Google Gemini API
- GitHub

5. Mathematical Formulation

Mean

Mean sales are calculated as:

Mean = Σx / n

where:

- x represents monthly sales
- n represents the number of months

Median

The median is the middle value after arranging the sales values in ascending order.

Variance

Variance measures how much the sales values differ from the mean.

Population variance:

Variance = Σ(x - μ)² / n

Standard Deviation

Standard deviation is the square root of variance.

Standard Deviation = √Variance

Growth Rate

Monthly growth rate is calculated as:

Growth Rate (%) = ((Current Sales - Previous Sales) / Previous Sales) × 100

Three-Month Moving Average

Moving Average = (Sales₁ + Sales₂ + Sales₃) / 3

Next-Month Prediction

The next month's sales are estimated using the average sales of the last three months.

6. AI Integration

The application uses the Google Gemini API to analyze the calculated sales information and generate a structured sales report containing:

- Overall trend
- Important insights
- Possible reasons
- Business recommendations

The AI receives calculated statistical information rather than raw sensitive information.

7. Setup

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Move into the project folder:

cd Sales_AI_Demo

Install the required packages:

pip install streamlit pandas numpy matplotlib google-genai

Set the Gemini API key as an environment variable.

On Windows PowerShell:

$env:GEMINI_API_KEY="YOUR_API_KEY"

Do not publish the API key in GitHub.

8. Running the Application

Run:

python -m streamlit run app.py

The application will open in the browser at:

http://localhost:8501

9. Usage

1. Start the Streamlit application.
2. Upload a CSV file containing "Month" and "Sales" columns.
3. The application validates the uploaded data.
4. View the statistical analysis.
5. Explore the sales charts.
6. View growth rates and moving averages.
7. Check the next-month prediction.
8. View sales alerts.
9. Generate the Gemini AI sales report.

10. Testing

The application was tested using:

- Valid sales CSV data
- Invalid CSV data
- Missing required columns
- Numeric sales validation
- Sales growth calculation
- Statistical calculations
- Chart generation
- Next-month prediction
- Gemini API integration
- Streamlit application execution

11. Screenshots

Add screenshots of:

1. Main dashboard
2. Sales charts
3. Mathematical formulation
4. Gemini AI sales report
5. Next-month prediction
6. Sales alerts

12. Project Structure

Sales_AI_Demo/
│
├── app.py
├── sales_data.csv
├── gemini_test.py
├── README.md
└── requirements.txt

13. Future Improvements

- Database integration
- More advanced forecasting
- Multiple AI model support
- Regional and product-level analysis
- Automated report export
- Improved dashboard customization

14. Conclusion

The project combines mathematics, data analytics, visualization, and Generative AI to create an intelligent sales analysis application.

It demonstrates how mathematical calculations and AI-generated insights can be combined in a practical Python-based software application.