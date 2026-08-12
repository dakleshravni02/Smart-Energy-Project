import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# --- CONFIG ---
devices = ['Lighting_01', 'HVAC_01', 'Server_01', 'Elevator_01']
start_date = datetime.now() - timedelta(days=14)
end_date = datetime.now()

# --- GENERATE FAKE DATA ---
timestamps = pd.date_range(start=start_date, end=end_date, freq='H')
data = []

for t in timestamps:
    for d in devices:
        base = np.random.uniform(0.5, 2.0)
        fluctuation = np.random.uniform(-0.3, 0.3)
        value = max(0, base + fluctuation)
        data.append([t, d, round(value, 2)])

df = pd.DataFrame(data, columns=['Timestamp', 'DeviceID', 'Consumption_kWh'])
df.to_csv('past_data.csv', index=False)
print("✅ 14 days of historical data saved as past_data.csv")
