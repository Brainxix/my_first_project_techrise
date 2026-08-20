
''' working with pandas
pandas series 
pandas dataframe'''
import pandas as pd
import numpy as np

#printing data
# data = [1,2,3,4,5,6,8]
# f = pd.Series(data)
# print(type(f))
# print(f)

#mixing data with strings

# data = [1,2,3,"list",4,5,"name",6,8]
# f = pd.Series(data)
# print(type(f))
# print(f)

# indexing the data

data = [1,2,3,4,5,6,8]
f = pd.Series(data, index=["a","b","c","d","e","f","g"])
print(type(f))
print(f)

#creating list of names 

data = ['Desire', 'Henrietta', 'Thinkpad']
f = pd.Series(data)
print(type(f))
print(f)

#can be used for arithmetic operation

s1 = pd.Series([1,2,3], index=["a","b","c"])
s2 = pd.Series([4,5,6], index=["a","b","c"])
print(s1 + s2)

data = [1,2,3,np.nan,5,6,8]
f = pd.Series(data)
print(type(f))
print(f.fillna(0))

#==========WORKING WITH DATAFRAME=============

Data = {
    'name': ['John','Anna','Moses'],
    'age':[11,22,33],
    'ocuppation':['student','farmer','bricklayer'] 
}
df = pd.DataFrame(Data)
print(df)