import json
import pandas as pd
import numpy as ny

def load(path):
    # load the json context into a file 
    with open(path) as file:
      records = json.load(file)
    return records

def getTransactions(records):
  # flattens the nested json file and extract the transactions
  return pd.json_normalize(records,record_path="transactions", meta=["date"])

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
  
records = load("airport.json")
rawData = getTransactions(records)

# bare bones interface used to select transactions for a specific day
print("View Transaction Data\n Select a Date (01 - 30)")
selectDate = input("Enter Date:")
transformedData = transformTransactions(searchTrans(rawData, selectDate))

print(transformedData.to_string())
