import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("zomato-data-.csv")
df.columns=df.columns.str.strip().str.title() 

df["Rate"]=df["Rate"].str.replace("/5","",regex=False).str.strip()            #convert rate into int 
df["Rate"]=pd.to_numeric(df["Rate"])


df["Book_Table"]=df["Book_Table"].map(             #convert book table into int 
    {
        "Yes":1,
        "No":0
    }
)

Booking_Count = df["Book_Table"].value_counts()                      # table booking anlysis
print("Table Booking Count: ",Booking_Count)

Booking_Rating=df.groupby("Book_Table")["Rate"].mean()                    # compare booking ratings
print("Booking rating: ",Booking_Rating)

Booking_Count.plot(kind='bar')                                             #graph
plt.title("Restaurant Table Booking Availability")
plt.xlabel("Table Booking(0 = No, 1 = Yes)")
plt.ylabel("Number of Restaurants")

plt.tight_layout()
plt.savefig("table_booking_analysis.png")                              
plt.show()