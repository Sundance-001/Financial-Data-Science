import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pandas import DataFrame

df = pd.read_csv(r"C:\Users\gh\Desktop\NSE_data_all_stocks_2024_jan_to_oct.csv")
df.columns
df.index
df.loc[20] # value corresponding to index 20
df.iloc[40:58]
segment_df = df.iloc[100:120] # creates another data frame
print(f"{40 * '#'} ")
segment_df['Change'].describe() # selects column change and displays properties
#segment_df['Volume'].mean().dropna()

# financial data 
print(f"{40 * '#'} ")
np.random.seed(100)
a = np.random.standard_normal((9,4))
a
df = pd.DataFrame(a) # creating a data frame object from a
df.columns = ['no1', 'no2','no3', 'no4']
df
df['no2'].mean()

# generating a date time index object
dates  = pd.date_range('2019-1-1', periods=9 , freq = 'ME')
dates
df.index = dates # adding dates as the index to the df obj
df
df.values
# basic analytics
print(f"{40 * '#'} ")
df.info()
df.describe()
df.sum(axis=1) # row wise
df.sum(axis = 0) # colimn wise
group_no3 = df.groupby('no3')
group_no3.size()
group_no3.mean()
df['Quarter'] =  ['Q1', 'Q1', 'Q1', 'Q2', 'Q2',
 'Q2', 'Q3', 'Q3', 'Q3']
groups = df.groupby('Quarter')
groups
groups.size()
groups.mean()
groups.max()
groups.min()
table = DataFrame(groups.aggregate([min,max]).round(2))
table
table.sum()
groups.sum()
## visualization
table_mean = pd.DataFrame(table.mean())
table_mean
groups2 = pd.DataFrame(df.groupby('Quarter'))
groups2
blue =DataFrame(groups2[1])
blue





