# Simple demand forecasting using moving average
import pandas as pd
import matplotlib.pyplot as plt

# Create sample data (last 30 days of customer demand)
data = {'day': range(1, 31),
        'demand': [120, 125, 130, 128, 135, 140, 145, 142, 148, 150,
                   155, 160, 158, 162, 165, 170, 175, 172, 178, 180,
                   185, 190, 188, 192, 195, 200, 205, 210, 208, 215]}
df = pd.DataFrame(data)

# Calculate 7-day moving average forecast
df['forecast_7day'] = df['demand'].rolling(window=7).mean()

# Plot actual vs forecast
plt.figure(figsize=(10,5))
plt.plot(df['day'], df['demand'], label='Actual Demand', marker='o')
plt.plot(df['day'], df['forecast_7day'], label='7-Day Forecast', linestyle='--')
plt.xlabel('Day')
plt.ylabel('Demand')
plt.title('Demand Forecasting Using Moving Average')
plt.legend()
plt.grid(True)
plt.savefig('forecast_plot.png')
plt.show()

print("Forecast for next day:", df['forecast_7day'].iloc[-1])
