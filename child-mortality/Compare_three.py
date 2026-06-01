import pandas as pd
import matplotlib.pyplot as plt


df= pd.read_csv("child-mortality/child-mortality.csv")

india_data=df[df["Entity"]=="India"]

print(india_data.head())

#comparison of the data of India with Pakistan and Brazil

pak_data = df[df["Entity"]== "Pakistan"]
Brazil_data = df[df["Entity"]== "Brazil"]
india_data = df[df["Entity"]== "India"]

ax = plt.gca()

pak_data.plot(x='Year', y='Under-five mortality rate (selected)', color='green', label='Pakistan', ax=ax)
Brazil_data.plot(x='Year', y='Under-five mortality rate (selected)', color='red', label='Brazil', ax=ax)
india_data.plot(x='Year', y='Under-five mortality rate (selected)', color='blue', label='India', ax=ax)

plt.title("Historical child mortality rate: (1920-2023)", fontsize=20, fontweight='bold')

plt.ylabel("Mortality rate (%)", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)

# ... your other code ...
plt.grid(True, linestyle='--', alpha=0.6)

plt.tight_layout() 
plt.show()