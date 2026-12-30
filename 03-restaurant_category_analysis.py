import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("zomato-data-.csv")
df.columns=df.columns.str.strip().str.title() 

Category_Count = df['Listed_In(Type)'].value_counts()                        #restaurant category analysis
Category_Count.plot(kind='pie', autopct='%1.1f%%')                           #graph of restaurant categories
plt.title("Distribution of Restaurant Categories")
plt.ylabel("")

plt.tight_layout()
plt.savefig("restaurant_categories.png")                                   
plt.show()