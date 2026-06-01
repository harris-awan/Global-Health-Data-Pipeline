import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("child-mortality/child-mortality.csv")

df["Entity"]=df["Entity"].str.strip()
pak_data=df[df["Entity"]=="Pakistan"]

pak_data.plot(x='Year', y='Under-five mortality rate (selected)', color= 'green')

plt.show()