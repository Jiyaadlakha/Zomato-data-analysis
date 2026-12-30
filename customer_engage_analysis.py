import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("zomato-data-.csv")
df.columns=df.columns.str.strip().str.title()         # cleaning
Top_Votes = df.sort_values(
    by="Votes",
    ascending=False
)[["Name", "Votes"]].head(10)

sns.barplot(data=Top_Votes, x="Votes", y="Name")        #plot

plt.title("Top 10 Restaurants by Customer Votes")
plt.xlabel("Number of Votes")
plt.ylabel("Restaurant Name")

plt.tight_layout()
plt.savefig("customer_votes.png",dpi=300)
plt.show()