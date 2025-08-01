import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# Title
st.title("📊 Classroom Power Consumption Estimator")

# Sidebar - Custom Fan Input
st.sidebar.header("⚙ Customize Your Fan")
custom_fan_wattage = st.sidebar.number_input("Enter your fan's wattage (W)", min_value=25, max_value=100, value=75)

if custom_fan_wattage < 75 or custom_fan_wattage > 90:
    st.warning("⚠️ Typical fan wattage is between 75W and 90W. You entered a custom value.")

# Appliance Data
appliances = {
    "Fan": {"quantity": 6, "power_watts": custom_fan_wattage},
    "Tube Light": {"quantity": 7, "power_watts": 40},
    "Projector": {"quantity": 1, "power_watts": 300},
    "Laptop Charging Socket": {"quantity": 8, "power_watts": 65}
}

# Constants
usage_hours_per_day = 6
electricity_cost_per_unit = 6  # ₹
days_per_month = 30

# Energy and Cost Calculation
st.subheader("Appliance Usage Summary")
total_energy_kwh_per_day = 0
total_cost_per_day = 0

appliance_names = []
daily_energy_values = []

for appliance, info in appliances.items():
    quantity = info["quantity"]
    power_watts = info["power_watts"]
    energy_kwh = (quantity * power_watts * usage_hours_per_day) / 1000
    cost = energy_kwh * electricity_cost_per_unit

    total_energy_kwh_per_day += energy_kwh
    total_cost_per_day += cost

    appliance_names.append(appliance)
    daily_energy_values.append(energy_kwh)

    st.markdown(f"{appliance}: {quantity} × {power_watts}W × {usage_hours_per_day}h = {energy_kwh:.2f} kWh → ₹{cost:.2f}")

# Monthly Stats
total_energy_kwh_per_month = total_energy_kwh_per_day * days_per_month
total_cost_per_month = total_cost_per_day * days_per_month

st.markdown("---")
st.success(f"🔋 *Total Energy per Day*: {total_energy_kwh_per_day:.2f} kWh")
st.success(f"💰 *Cost per Day*: ₹{total_cost_per_day:.2f}")
st.info(f"📅 *Monthly Energy*: {total_energy_kwh_per_month:.2f} kWh")
st.info(f"💸 *Monthly Cost*: ₹{total_cost_per_month:.2f}")

# Bar Chart
st.markdown("### 📉 Daily Energy by Appliance")
fig, ax = plt.subplots()
bars = ax.bar(appliance_names, daily_energy_values, color='skyblue')
ax.set_ylabel('kWh')
ax.set_title('Daily Energy Consumption')
ax.bar_label(bars, fmt='%.2f')
st.pyplot(fig)

# Custom Fan Breakdown
st.markdown("### 🧮 Custom Fan Power Usage Analysis")
fan_power = custom_fan_wattage
fan_hours = 6
fan_per_day_kwh = (fan_power * fan_hours) / 1000
fan_cost_per_day = fan_per_day_kwh * electricity_cost_per_unit
fan_per_month_kwh = fan_per_day_kwh * days_per_month
fan_cost_per_month = fan_per_month_kwh * electricity_cost_per_unit

st.info(f"🔌 Fan Wattage: {fan_power}W")
st.markdown(f"- *Per Day*: {fan_per_day_kwh:.3f} kWh → ₹{fan_cost_per_day:.2f}")
st.markdown(f"- *Per Month*: {fan_per_month_kwh:.3f} kWh → ₹{fan_cost_per_month:.2f}")

# Energy Trend Chart
st.markdown("### 📈 Energy Usage Trend Over 30 Days")
days = np.arange(1, 31)
energy_trend = total_energy_kwh_per_day + np.random.normal(0, 0.3, 30)  # simulated small variation
fig_line, ax_line = plt.subplots()
ax_line.plot(days, energy_trend, marker='o', color='green')
ax_line.set_title("Energy Over 30 Days")
ax_line.set_xlabel("Day")
ax_line.set_ylabel("kWh")
st.pyplot(fig_line)

# Prediction Feature
st.markdown("### 🔮 Energy Prediction for Next 10 Days")
X = np.array(days).reshape(-1, 1)
y = energy_trend.reshape(-1, 1)

model = LinearRegression().fit(X, y)
future_days = np.arange(31, 41).reshape(-1, 1)
future_pred = model.predict(future_days)

fig_pred, ax_pred = plt.subplots()
ax_pred.plot(days, energy_trend, label="Actual", marker='o')
ax_pred.plot(future_days, future_pred, label="Predicted", linestyle='--', marker='x', color='red')
ax_pred.set_title("Next 10 Days Energy Forecast")
ax_pred.set_xlabel("Day")
ax_pred.set_ylabel("kWh")
ax_pred.legend()
st.pyplot(fig_pred)

# Pie Chart
st.markdown("### 🥧 Appliance Contribution to Daily Energy")
fig_pie, ax_pie = plt.subplots()
ax_pie.pie(daily_energy_values, labels=appliance_names, autopct='%1.1f%%', startangle=90)
ax_pie.axis('equal')
st.pyplot(fig_pie)

# Simulated 5-day Bar Chart
st.markdown("### 📊 Energy Comparison for 5 Days")
sample_days = ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5"]
daily_variation = [total_energy_kwh_per_day + i * 0.5 for i in range(5)]
fig_bar_days, ax_bar_days = plt.subplots()
ax_bar_days.bar(sample_days, daily_variation, color='orange')
ax_bar_days.set_ylabel('kWh')
ax_bar_days.set_title('Energy Over 5 Days')
st.pyplot(fig_bar_days)

# CSV Export
st.markdown("### 📥 Download Energy Report")
report_df = pd.DataFrame({
    "Appliance": appliance_names,
    "Energy (kWh)": daily_energy_values,
    "Monthly Cost (₹)": [e * days_per_month * electricity_cost_per_unit for e in daily_energy_values]
})
csv = report_df.to_csv(index=False).encode('utf-8')
st.download_button("Download CSV Report", csv, "energy_report.csv", "text/csv")
