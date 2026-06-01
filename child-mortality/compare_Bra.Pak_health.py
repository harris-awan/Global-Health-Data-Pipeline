import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("child-mortality/child-mortality.csv")

#compare the data of Pakistan and Brazil
#df["Entity"] = df["Entity"].str.strip()
pak_data = df[df["Entity"] == "Pakistan"]
Brazil_data = df[df["Entity"] == "Brazil"]

ax = plt.gca()
 
pak_data.plot(x="Year", y = "Under-five mortality rate (selected)", color= 'green', label= "pakistan", ax=ax)
Brazil_data.plot(x="Year", y = "Under-five mortality rate (selected)", color= 'red', label= "Brazil", ax=ax)


plt.title(  "Under-five mortality rate: Pakistan vs Brazil")

plt.show()