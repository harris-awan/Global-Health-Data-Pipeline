import pandas as pd
import matplotlib.pyplot as plt


df=pd.read_csv("child-mortality/child-mortality.csv")

#df["Entity"]=df["Entity"].str.strip()
Brazil_data=df[df["Entity"]=="Brazil"]

print(Brazil_data.describe())


Brazil_data.plot(x="Year", y="Under-five mortality rate (selected)", color= 'red')

plt.show()


Brazil_data.tail()
