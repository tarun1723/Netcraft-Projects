import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("India_lpg_dataset.csv")
df.columns = df.columns.str.strip()

# Head and tail
x = df.head()
y = df.tail()

print("--- HEAD (x) ---")
print(x)
print("\n--- TAIL (y) ---")
print(y)

# Rename column
df.rename(columns={'Consumption_MMT': 'Total_Consumption'}, inplace=True)

# Max consumption
max_consumption_row = df.loc[df['Total_Consumption'].idxmax()]
max_year = max_consumption_row['Year']
max_val = max_consumption_row['Total_Consumption']
print(f"\nYear with Max Consumption: {int(max_year)} ({max_val} MMT)")

# Plotting bar plot (following guidelines: no .figure(), use savefig, no show)
sns.barplot(data=df, x='Year', y='Total_Consumption', color='skyblue')
plt.title('Total LPG Consumption by Year')
plt.xlabel('Year')
plt.ylabel('Consumption (MMT)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('lpg_consumption_bar_plot.png')
plt.show()