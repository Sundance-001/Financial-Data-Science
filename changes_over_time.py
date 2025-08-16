# -*- coding: utf-8 -*-
"""
Created on Sat Aug 16 11:04:04 2025

@author: gh
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#from financial_data_series import*
filename = r"C:\Users\gh\Desktop\Financial Times Series\tr_eikon_eod_data.csv"
data = pd.read_csv(filename, parse_dates= True, index_col = 0)
#absolute differences
absolute_diff = pd.DataFrame(data.diff()) # absolute changes between 2 index values
absolute_diff.mean()
absolute_diff.describe()
# percent returns
percent_change = pd.DataFrame(data.pct_change().round(3))
percent_change.describe()
percent_change.mean().plot(kind = 'bar', figsize = (10,6))
percent_change.std().plot(kind= 'bar', figsize = (10,6))
# log returns 
rets = np.log(data/ data.shift(1))
log_returns = pd.DataFrame(rets.round(3))
rets.cumsum().apply(np.exp).plot(figsize = (10,6),subplots = True) # Plots the cumulative log returns over time; first the cumsum() method is called,
 # then np.exp() is applied to the results.
 