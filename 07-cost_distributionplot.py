import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("zomato-data-.csv")
df.columns=df.columns.str.strip().str.title() 

sns.histplot(df[ "Approx_Cost(For Two People)"].dropna(), bins=10, kde=True)      #cost distribution

plt.title("Distribution of Restaurant Cost")                                       # graph of cost
plt.xlabel("Approximate Cost for Two People (₹)")                
plt.ylabel("Number of Restaurants")

plt.savefig("customer_spending.png")                                    
plt.show()

sns.scatterplot(                                                #relation between cost and ratings
    data=df,
    x= "Approx_Cost(For Two People)",
    y="Rate"
)

plt.title("Relationship Between Cost and Rating")                  #graph btw cost and rating
plt.xlabel("Approximate Cost for Two (₹)")
plt.ylabel("Restaurant Rating")

plt.tight_layout()
plt.savefig("cost_vs_rating.png")
plt.show()