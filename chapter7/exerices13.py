import pandas as pd

def create_series():
    return pd.series([10,20,30], index=['A','B','C'])

print(create_series())

print()
print()

def create_dataframe():
    data ={'Name':['Alex','sam'],'score':[88,92]}
    return pd.DataFrame(data)

print(create_dataframe())