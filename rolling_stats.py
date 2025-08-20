# -*- coding: utf-8 -*-
"""
Created on Sat Aug 16 11:48:52 2025

@author: gh
"""
import pandas as pd
import numpy as np

sym = 'AAPL.O'
window = 20
filename = r"C:\Users\gh\Desktop\Financial Times Series\tr_eikon_eod_data.csv"
data = pd.read_csv(filename, parse_dates= True, index_col = 0).dropna()
data = pd.DataFrame(data[sym]) # data[sym] returns a Series
#pd.DataFrame(data[sym])returns a DataFrame with 1 column
data['min'] = data[sym].rolling(window = window).min()
data['mean'] = data[sym].rolling(window = window).mean()
data['std'] = data[sym].rolling(window = window).std()
data['median'] = data[sym].rolling(window = window).median()
data['max'] = data[sym].rolling(window = window).max()
data['ewma'] = data[sym].ewm(halflife = 0.5, min_periods = window).mean()
data.dropna()
data
#plotting mean, max and min values
ax = data[['min','mean', 'mean']].iloc[-200:].plot(figsize = (10,6), style = ['g--','r--', 'b--'], lw = 0.8)
data[sym].iloc[-200:].plot(ax = ax, lw= 2.0, style = 'r') # plotting original
