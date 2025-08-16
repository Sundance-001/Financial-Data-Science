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
data = pd.read_csv(filename, parse_dates= True, index_col = 0)
data = pd.DataFrame(data[sym]).dropna()

stock_data = pd.DataFrame(data[sym]).dropna()

stock_data[min] = stock_data.rolling(window = window).min()
data[min] = data[sym].rolling(window= window).mean()
stock_data.dropna().head()
