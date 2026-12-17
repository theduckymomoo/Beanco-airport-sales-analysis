
import json
import pandas as pd
import numpy as ny
import matplotlib.pyplot as plt

def load(path):
    # load the json context into a file 
    with open(path) as file:
      records = json.load(file)
    return records

def getTransactions(records):
  # flattens the nested json file and extract the transactions
  return pd.json_normalize(records,record_path="transactions", meta=["date"])


def clean(df):
   df = df.drop_duplicates()  # drop duplicates
   df = df.dropna() # drop missing values

   return df

def searchTrans(df,date):
   # gets the transactions for a specific date
   result = df[df["date"].str[-2:] == date]
   return result

def transformTransactions(df):
    # add columns to the datafrmme and reorders the columns
    df["revenue"] = df["qty"] * df["unit_price"]
    df["price with discount"] = df["revenue"] - (df["revenue"] * (df["discount_pct"]/100))
    df["difference"] = df["unit_price"] - df["unit_cost"]
    df = df.iloc[:,[0,1,2,6,3,7,4,5]]
    return df

def barGraph(df,name):
   # bar graph plot using plt
   x = list(df['item'])
   y = list(df[name])
   plt.bar(x,y,width=0.7)

   plt.title('Item Sales')
   plt.xlabel('Items')
   plt.ylabel(name)

   plt.show()