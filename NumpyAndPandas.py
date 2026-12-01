### intro to pandas 
### create a data frame from a list 

import pandas as pd 

a =[1,2,3,4,5]
df = pd.DataFrame(a)
print(df)  
print("#" * 50)

import pandas as pd 

myvar = {'cars' : ["bmw","tayota", "ford"],'passing' : [2,4,6]}
df = pd.DataFrame(myvar)
print(df)
print("#" * 50)

##### read csv file
import pandas as pd

df = pd.read_csv('data.csv')

print(df.to_string())

### pasndas series 

import pandas as pd 
a=[1,2,3,4,5]
myvar1 = pd.Series(a)
print(myvar1)
print("#" * 50)

#### labels

import pandas as pd 
a=[1,7,2]
myvar2= pd.Series(a,index= ["x","y","z"])
print(myvar2)
print("#" * 50)
calories = {"day1": 430, "day2": 370, "day3": 330}
array1 = pd.Series(calories, index = ["day1","day2"])
print(array1)

### analyzing data 

import pandas as pd 
df0 = pd.read_csv('data.csv')
print(df0.head(10))
print(df0.tail(10))
print(df0.info())
print("#" * 50)


### data cleaning 
### empty cells 

import pandas as pd 

df = pd.read_csv('data.csv')
new_df = df.dropna()
print(new_df.to_string())

#### remove all rows with any empty cells

import pandas as pd 

df2 = pd.read_csv('data.csv')
new_df2 = df2.dropna(inplace = True)
print(df2.to_string())

print("#" * 50)

import pandas as pd 

df3 = pd.read_csv('data.csv')
new_df3 = df3.fillna(130)
print(new_df3.to_string())

print("#" * 50)

##replace using mean() , median() , or mode()

##mean()

import pandas as pd 

df4 = pd.read_csv('data.csv')
x = df4["Calories"].mean()
df4.fillna({"Calories": x} , inplace = True)

##median()

import pandas as pd 
df5 = pd.read_csv('data.csv')
x = df5["Calories"].median()
df5.fillna({"Calories":x}, inplace = True)

##mode()

import pandas as pd
df6 = pd.read_csv('data.csv')
x = df6["Calories"].mode()
df6.fillna({"Calories":x,}, inplace = True)

print("#" * 50)

### data of wrong format 

#import pandas as pd 

#df = pd.read_csv('data.csv')
#df['date'] = pd.to_datetime(df['date'], format = '%d/%m/%Y')
#print(df.to_string())

### removing rows 

#df.dropna(subset=["date"], inplace = True)


##### wrong data
#### replacing values

df.loc[7,'Duration'] = 45

### loop through all values in columns 

for x in df.index:
  if df.loc[x,"Duration"] > 140:
    df.loc[x,"Duration"] = 140

### removing rows

for x in df.index:
  if df.loc[x,"Duration"] >110:
    df.drop[x,"Duration"] = 110


#### removing duplicates

print(df.duplicated())

### to remove duplicates, use the drop_duplicates() method.

df.drop_duplicates(inplace = True)



