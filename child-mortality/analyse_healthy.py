import pandas as pd

# 1. Load the spreadsheet
df = pd.read_csv("child-mortality/child-mortality.csv")
df['Entity'] = df['Entity'].str.strip()

# 2. Filter for Pakistan from 1990 onwards
pakistan = df[df['Entity'] == 'Pakistan']
recent = pakistan[pakistan['Year'] >= 1990]

# 3. Calculate the absolute statistical decline
# .iloc[0] gets the 1990 value, .iloc[-1] gets the 2023 value
decline = recent['Under-five mortality rate (selected)'].iloc[0] - recent['Under-five mortality rate (selected)'].iloc[-1]

print("==================================================")
print(f"Pakistan reduced child mortality by {round(decline, 2)}% since 1990.")
print("==================================================")