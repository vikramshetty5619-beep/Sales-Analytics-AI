import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from google import genai

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="Sales Analytics AI",
    page_icon="📊",
    layout="wide"
)

# ---------------- WELCOME SCREEN ----------------

if "started" not in st.session_state:
    st.session_state.started = False

if not st.session_state.started:

    st.markdown("""
        <style>
        .welcome-box {
            text-align: center;
            padding: 80px 20px;
        }

        .welcome-title {
            font-size: 55px;
            font-weight: 700;
            margin-bottom: 15px;
        }

        .welcome-subtitle {
            font-size: 22px;
            margin-bottom: 10px;
        }

        .welcome-description {
            font-size: 17px;
            margin-bottom: 35px;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="welcome-box">
            <div class="welcome-title">📊 Welcome to Sales Analytics AI</div>
            <div class="welcome-subtitle">
                Turn your sales data into meaningful insights.
            </div>
            <div class="welcome-description">
                Analyze sales, visualize trends, calculate statistics,
                and generate intelligent business insights.
            </div>
        </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Get Started", use_container_width=True):
        st.session_state.started = True
        st.rerun()

    st.stop()

# ---------------- EXISTING WEBSITE ----------------

st.title("📊 Sales Analytics and AI Report Generator")


# Upload sales CSV file
st.sidebar.header("📁 Upload Sales Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("sales_data.csv")
    
# Check required columns
if "Month" not in df.columns or "Sales" not in df.columns:
    st.error("❌ CSV must contain 'Month' and 'Sales' columns.")
    st.stop()
# Check for empty data
if df.empty:
    st.error("❌ The uploaded CSV is empty.")
    st.stop()

# Convert Sales to numbers
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

# Check for invalid sales values
if df["Sales"].isna().any():
    st.error("❌ Sales column contains invalid or missing values.")
    st.stop()
# Calculate growth rate
df["Growth Rate (%)"] = df["Sales"].pct_change() * 100

# Calculate 3-month moving average
df["Moving Average"] = df["Sales"].rolling(3).mean()
# Interactive month filter
st.subheader("🔍 Filter Sales by Month")

selected_month = st.selectbox(
    "Choose a month",
    df["Month"].tolist()
)

selected_data = df[df["Month"] == selected_month]

st.write("Sales for", selected_month)

st.metric(
    "Selected Month Sales",
    f"₹{selected_data['Sales'].iloc[0]:,.0f}"
)
st.subheader("📋 Sales Data")
st.dataframe(df)

# Total sales
total_sales = df["Sales"].sum()

# Average sales
average_sales = df["Sales"].mean()

# Highest sales
highest_sales = df["Sales"].max()
# lowest sales
lowest_sales = df["Sales"].min()
# Additional statistical analysis
median_sales = df["Sales"].median()
variance_sales = df["Sales"].var()
standard_deviation = df["Sales"].std()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Average Monthly Sales", f"₹{average_sales:,.0f}")
col3.metric("Highest Monthly Sales", f"₹{highest_sales:,.0f}")
col4.metric("Lowest Monthly Sales", f"₹{lowest_sales:,.0f}")
# Mathematical Formulation
st.subheader("🧮 Mathematical Formulation")

st.markdown("""
### 1. Mean
The mean represents the average monthly sales.

\[
\\bar{x} = \\frac{\\sum_{i=1}^{n} x_i}{n}
\]

### 2. Median
The median is the middle value after arranging sales values in ascending order.

### 3. Variance
Variance measures how much the sales values vary from the mean.

\[
s^2 = \\frac{\\sum_{i=1}^{n}(x_i-\\bar{x})^2}{n-1}
\]

### 4. Standard Deviation
Standard deviation is the square root of variance.

\[
s = \\sqrt{s^2}
\]

### 5. Growth Rate
Growth rate measures the percentage change from the previous month.

\[
Growth\\ Rate = \\frac{Current\\ Sales - Previous\\ Sales}{Previous\\ Sales} \\times 100
\]

### 6. 3-Month Moving Average
The moving average smooths short-term sales fluctuations.

\[
MA_t = \\frac{x_t+x_{t-1}+x_{t-2}}{3}
\]

### 7. Next-Month Prediction
The next month's sales are predicted using the average of the latest three months.

\[
Predicted\\ Sales = \\frac{x_{t-2}+x_{t-1}+x_t}{3}
\]
""")
st.subheader("📐 Statistical Analysis")

stat1, stat2, stat3 = st.columns(3)

with stat1:
    st.metric("Median Sales", f"₹{median_sales:,.0f}")

with stat2:
    st.metric("Variance", f"{variance_sales:,.0f}")

with stat3:
    st.metric("Standard Deviation", f"₹{standard_deviation:,.0f}")

# Sales trend chart
st.subheader("📈 Monthly Sales Trend")

fig, ax = plt.subplots()

ax.plot(
    df["Month"],
    df["Sales"],
    marker="o"
)

ax.set_xlabel("Month")
ax.set_ylabel("Sales (₹)")
ax.set_title("Monthly Sales Trend")

st.pyplot(fig)

# Moving average chart
st.subheader("📊 Sales and Moving Average")

fig2, ax2 = plt.subplots()

ax2.plot(
    df["Month"],
    df["Sales"],
    marker="o",
    label="Sales"
)

ax2.plot(
    df["Month"],
    df["Moving Average"],
    marker="o",
    label="3-Month Moving Average"
)

ax2.set_xlabel("Month")
ax2.set_ylabel("Sales (₹)")
ax2.legend()

st.pyplot(fig2)
# Growth Rate Chart
st.subheader("📈 Monthly Growth Rate")

fig3, ax3 = plt.subplots()

ax3.bar(
    df["Month"],
    df["Growth Rate (%)"]
)

ax3.set_xlabel("Month")
ax3.set_ylabel("Growth Rate (%)")
ax3.set_title("Monthly Sales Growth Rate")

st.pyplot(fig3)

# AI-style report

st.subheader("🤖 Gemini AI Sales Report")

if df["Sales"].iloc[-1] > df["Sales"].iloc[0]:
    trend = "Sales show an overall increasing trend."
else:
    trend = "Sales show an overall decreasing trend."

best_month = df.loc[df["Sales"].idxmax(), "Month"]
worst_month = df.loc[df["Sales"].idxmin(), "Month"]

highest_growth_index = df["Growth Rate (%)"].idxmax()
highest_growth_month = df.loc[highest_growth_index, "Month"]

lowest_growth_index = df["Growth Rate (%)"].idxmin()
lowest_growth_month = df.loc[lowest_growth_index, "Month"]

report = f"""
### 📊 Sales Analysis

- **Overall Trend:** {trend}
- **Total Sales:** ₹{total_sales:,.0f}
- **Average Monthly Sales:** ₹{average_sales:,.0f}
- **Median Sales:** ₹{median_sales:,.0f}
- **Best Performing Month:** {best_month}
- **Lowest Performing Month:** {worst_month}
- **Lowest Sales:** ₹{lowest_sales:,.0f}
- **Highest Growth Month:** {highest_growth_month}
- **Lowest Growth Month:** {lowest_growth_month}

### 💡 Key Insight

Sales generally show a positive trend throughout the year.
The business should study the factors that caused the strongest
growth and use those strategies to improve weaker months.

### 🎯 Recommendation

Focus on the strategies used during the best-performing months,
while investigating months with lower sales or negative growth.
"""

st.markdown(report)

# Next month sales prediction
st.subheader("🔮 Next Month Sales Prediction")

last_3_months = df["Sales"].tail(3)

predicted_sales = last_3_months.mean()

st.metric(
    "Predicted Next Month Sales",
    f"₹{predicted_sales:,.0f}"
)
if pd.isna(selected_data["Growth Rate (%)"].iloc[0]):
    st.info("Growth rate is not available for the first month.")
else:
    st.metric(
        "Growth Rate",
        f"{selected_data['Growth Rate (%)'].iloc[0]:.2f}%"
    )

st.write(
    "The prediction is based on the average sales of the last 3 months."
)

st.success("✅ Sales analysis completed successfully!")
# Sales alert
st.subheader("🚨 Sales Alerts")

for i in range(1, len(df)):
    previous_sales = df["Sales"].iloc[i - 1]
    current_sales = df["Sales"].iloc[i]
    current_month = df["Month"].iloc[i]

    if current_sales > previous_sales:
        st.success(
            f"📈 Sales increased in {current_month} "
            f"compared with the previous month."
        )

    elif current_sales < previous_sales:
        st.warning(
            f"📉 Sales decreased in {current_month} "
            f"compared with the previous month."
        )