import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("zomato-data-.csv")
df.columns=df.columns.str.strip().str.title() 

Online_Count = df["Online_Order"].value_counts()            #analysing online ordering behaviour
print("online ordering percentage: ",df["Online_Order"].value_counts(normalize=True)*100)

Online_Count.plot(kind='bar')                                    #graph btw no of res and online order
plt.title("Online Ordering Behaviour")
plt.xlabel("Online Order Availability")
plt.ylabel("Number of Restaurants")

plt.tight_layout()
plt.savefig("online_order_analysis.png")                         
plt.show()