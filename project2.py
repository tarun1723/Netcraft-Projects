import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load the new dataset
file_path = "india_cancer_patients_2022_2025.csv"
df = pd.read_csv(file_path)

# Clean any accidental trailing spaces from column names
df.columns = df.columns.str.strip()

# 2. Check head and tail, assign to x and y, and print them
x = df.head()
y = df.tail()

print("--- HEAD (x) ---")
print(x)
print("\n--- TAIL (y) ---")
print(y)
print("-" * 20)

# 3. Replace a column name (Example: Renaming 'State' to 'Patient_State')
df.rename(columns={'State': 'Patient_State'}, inplace=True)

# 4. Find the State with the maximum number of cases
state_counts = df['Patient_State'].value_counts().reset_index()
state_counts.columns = ['Patient_State', 'Case_Count']

max_state_row = state_counts.iloc[0]
max_state = max_state_row['Patient_State']
max_cases = max_state_row['Case_Count']

print(f"\nState with Max Cancer Cases: {max_state} ({max_cases} cases)")

# 5. Plot the Bar Plot (Sorted automatically from highest to lowest)
plt.figure(figsize=(10, 6))
sns.barplot(
    data=state_counts, 
    x='Patient_State', 
    y='Case_Count', 
    palette='Blues_r'
)

plt.title('Total Cancer Cases by State (2022 - 2025)')
plt.xlabel('State')
plt.ylabel('Number of Cases')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()