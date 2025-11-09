import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/mill_throughput_data.csv', parse_dates=['timestamp'])

# Quick sanity
print(df.head())
print('\nCorrelation matrix:')
print(df[['ore_feed_rate_tph','mill_power_kw','percent_solids','product_size_microns']].corr())

# Plots
plt.figure(figsize=(12,4))
plt.plot(df['timestamp'], df['ore_feed_rate_tph'])
plt.title('Ore Feed Rate (tph) Over Time')
plt.xlabel('Time'); plt.ylabel('tph'); plt.tight_layout()
plt.savefig('outputs_ore_feed.png', dpi=200)

plt.figure(figsize=(12,4))
plt.plot(df['timestamp'], df['mill_power_kw'])
plt.title('Mill Power (kW) Over Time')
plt.xlabel('Time'); plt.ylabel('kW'); plt.tight_layout()
plt.savefig('outputs_mill_power.png', dpi=200)

plt.figure(figsize=(12,4))
plt.plot(df['timestamp'], df['percent_solids'])
plt.title('Percent Solids Over Time')
plt.xlabel('Time'); plt.ylabel('%'); plt.tight_layout()
plt.savefig('outputs_percent_solids.png', dpi=200)

plt.figure(figsize=(12,4))
plt.plot(df['timestamp'], df['product_size_microns'])
plt.title('Product Size (microns) Over Time')
plt.xlabel('Time'); plt.ylabel('μm'); plt.tight_layout()
plt.savefig('outputs_product_size.png', dpi=200)

print('\nSaved plot images: outputs_ore_feed.png, outputs_mill_power.png, outputs_percent_solids.png, outputs_product_size.png')
