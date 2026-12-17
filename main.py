import businessLogic as logic

records = logic.load("airport.json")
rawData = logic.getTransactions(records)


# bare bones interface used to select transactions for a specific day
print(" Select a Date (01 - 30)")
selectDate = input("Enter Date: ")

transDay = logic.searchTrans(rawData, selectDate) # gets the transactions for a selected day

transformedData = logic.transformTransactions(transDay) # transforms the data

# groups the transacations by items and display only the iten and the revenue generated
itemGroupby = transformedData.groupby(['item']).agg(
    revenue = ('revenue','sum'),
    quantity = ('qty','sum')
).reset_index()
# display the data

print(transformedData)
print(itemGroupby)

# Added logic to select which metric to plot
barSelect = int(input("1.Revenue\n2.Quantity\nselect an option:"))

option = ''
if barSelect == 1:
    option = 'revenue'
elif barSelect == 2:
    option = 'quantity'
elif barSelect != 1 or barSelect != 2:
    print('invalid input')

if option:
    logic.barGraph(itemGroupby,option)
