import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("zomato-data-.csv")
df.columns=df.columns.str.strip().str.title() 

df["Rate"]=df["Rate"].str.replace("/5","",regex=False).str.strip()            #convert rate into int type
df["Rate"]=pd.to_numeric(df["Rate"])

df["Online_Order"]=df["Online_Order"].map(             #convert online order into int 
    {
        "Yes":1,
        "No":0
    }
)

Result=df.groupby("Online_Order")["Rate"].mean()                         # online order vs ratings
print("average ratings : ",Result)           

Result.plot(kind='bar')                                            # graph between order and ratings
plt.title("Online Ordering vs Average Rating")
plt.xlabel("Online Ordering Availability")
plt.ylabel("Average Rating")

plt.tight_layout()
plt.savefig("online_rating_comparison.png")                
plt.show()