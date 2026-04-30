import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import datetime

# Page config
st.set_page_config(page_title="Sales Dashboard 🛍️", layout="wide")

st.title("🛍️ Daily Sales Performance Dashboard")
st.markdown("Analyze retail sales over 60 days 📊")

# -----------------------------
# 📊 Data Generation
# -----------------------------
np.random.seed(42)

days = 60
dates = pd.date_range(end=datetime.date.today(), periods=days)

sales = np.random.randint(5000, 50000, size=days)

df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
})

# Add weekday/weekend info
df["Day"] = df["Date"].dt.day_name()
df["Type"] = df["Day"].apply(lambda x: "Weekend 🏖️" if x in ["Saturday", "Sunday"] else "Weekday 💼")

# -----------------------------
# 🧹 Data Overview
# -----------------------------
st.subheader("📄 Data Preview")
st.dataframe(df.head())

# -----------------------------
# 📈 Metrics
# -----------------------------
st.subheader("📊 Key Metrics")

daily_avg = df["Sales"].mean()
weekly_avg = df.resample('W', on='Date')["Sales"].mean().mean()
overall_total = df["Sales"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("📅 Daily Avg Sales", f"{daily_avg:,.0f}")
col2.metric("📆 Weekly Avg Sales", f"{weekly_avg:,.0f}")
col3.metric("💰 Total Sales", f"{overall_total:,.0f}")

# -----------------------------
# 🏆 Top & Low Days
# -----------------------------
st.subheader("🏆 Performance Insights")

top_days = df.nlargest(5, "Sales")
low_days = df.nsmallest(5, "Sales")

col1, col2 = st.columns(2)

with col1:
    st.write("🔥 Top 5 Sales Days")
    st.dataframe(top_days)

with col2:
    st.write("⚠️ Low Performing Days")
    st.dataframe(low_days)

# -----------------------------
# 📈 Sales Trend Line Chart
# -----------------------------
st.subheader("📉 Sales Trend Over Time")

fig_line = px.line(df, x="Date", y="Sales", title="Daily Sales Trend")

# Highlight best & worst days
best_day = df.loc[df["Sales"].idxmax()]
worst_day = df.loc[df["Sales"].idxmin()]

fig_line.add_scatter(
    x=[best_day["Date"]],
    y=[best_day["Sales"]],
    mode='markers+text',
    text=["Best 🎯"],
    marker=dict(size=12),
    name="Best Day"
)

fig_line.add_scatter(
    x=[worst_day["Date"]],
    y=[worst_day["Sales"]],
    mode='markers+text',
    text=["Worst ⚠️"],
    marker=dict(size=12),
    name="Worst Day"
)

st.plotly_chart(fig_line, use_container_width=True)

# -----------------------------
# 📊 Weekly Sales Bar Chart
# -----------------------------
st.subheader("📊 Weekly Sales Totals")

weekly_sales = df.resample('W', on='Date')["Sales"].sum().reset_index()

fig_bar = px.bar(weekly_sales, x="Date", y="Sales", title="Weekly Sales Totals")

st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# 🔍 Weekend vs Weekday Analysis
# -----------------------------
st.subheader("⚖️ Weekend vs Weekday")

type_avg = df.groupby("Type")["Sales"].mean().reset_index()

fig_type = px.bar(type_avg, x="Type", y="Sales", title="Average Sales Comparison")

st.plotly_chart(fig_type, use_container_width=True)

# -----------------------------
# ⬇️ Download Data
# -----------------------------
st.subheader("⬇️ Download Data")

csv = df.to_csv(index=False).encode('utf-8')
st.download_button("💾 Download CSV", csv, "sales_data.csv", "text/csv")

st.success("🎉 Dashboard Ready!")