import pandas as pd

# 1. Load the file
df = pd.read_csv("child-mortality/child-mortality.csv")

df['Entity'] = df['Entity'].str.strip()


print(df[df['Entity'] == 'Pakistan'])

pak_data = df[df['Entity'] == 'Pakistan']

print(pak_data.describe())

