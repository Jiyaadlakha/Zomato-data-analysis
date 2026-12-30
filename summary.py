import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("zomato-data-.csv")
print(df.head())
print(df.sample)                 #check how many row and columns
print(df.isna().sum())           #check for missing values
print(df.describe())               #statistical summary

df.columns=df.columns.str.strip().str.title()       #cleaning

print(df.info())                   #check for data type

print(df["Rate"].unique())                   #check dissimilarities if yes use error = coerce

df["Rate"]=df["Rate"].str.replace("/5","",regex=False).str.strip()            #convert rate into int type
df["Rate"]=pd.to_numeric(df["Rate"])

df["Online_Order"]=df["Online_Order"].map(             #convert online order into int 
    {
        "Yes":1,
        "No":0
    }
)

df["Book_Table"]=df["Book_Table"].map(             #convert book table into int 
    {
        "Yes":1,
        "No":0
    }
)

print(df.dtypes)                                     #check updated data types 

print("Highest rating :",df["Rate"].max())             # analysing how customer rate
print("Lowest rating :",df["Rate"].min()) 
print("Average rating :",df["Rate"].mean()) 
print("Total rating records: ",df["Rate"].count())

print("Highest spending: ",df["Approx_Cost(For Two People)"].max())                         # customer spending
print("Minimum spending:" ,df["Approx_Cost(For Two People)"].min()) 
print("Average spending: ",df["Approx_Cost(For Two People)"].mean())                       

#top 10 restaurant 
Top_Restaurants = df.sort_values(
    by="Rate",
    ascending=False
)[["Name", "Rate", "Votes"]].head(10)
print(Top_Restaurants)

print("========== FINAL PROJECT SUMMARY ==========")
print("Total Restaurants:", df.shape[0])
print("Average Restaurant Rating:", round(df["Rate"].mean(), 2))
print("Average Cost for Two:",round(df["Approx_Cost(For Two People)"].mean(), 2))
print("Restaurants Offering Online Ordering:",(df["Online_Order"] == 1).sum())
print("Restaurants Offering Table Booking:",(df["Book_Table"] == 1).sum())
print("Most Common Restaurant Category:",df["Listed_In(Type)"].mode()[0])
print("Total Customer Votes:", df["Votes"].sum())
print("\nAnalysis Completed Successfully!")