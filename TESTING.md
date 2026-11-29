Testing Report — Sales Analytics and AI Report Generator

1. Functional Testing

Test Case| Expected Result| Result
Run Streamlit application| Dashboard opens successfully| PASS
Load valid sales CSV| Sales data loads correctly| PASS
Upload invalid CSV| Validation error is displayed| PASS
Calculate total and average sales| Correct values are displayed| PASS
Calculate median| Correct median is displayed| PASS
Calculate variance and standard deviation| Statistical values are displayed| PASS
Calculate growth rate| Monthly growth rates are displayed| PASS
Display sales charts| Charts are generated correctly| PASS
Calculate moving average| Moving average is displayed| PASS
Predict next-month sales| Prediction is displayed| PASS
Display sales alerts| Increase/decrease alerts are displayed| PASS
Generate Gemini AI report| AI-generated report is displayed| PASS

2. Validation Testing

The application was tested with an invalid CSV file that did not contain the required "Month" and "Sales" columns.

Expected result:

CSV must contain 'Month' and 'Sales' columns.

The application correctly rejected the invalid file.

3. AI Integration Testing

The Gemini API was tested separately before integrating it into the Streamlit application.

The API successfully returned a generated response, confirming that the Gemini API connection was working.

The integrated application was then tested and successfully displayed the Gemini-generated sales analysis.

4. Result

All major functional tests passed successfully.

The application successfully combines mathematical analysis, data visualization, and Generative AI in a Python-based Streamlit application.