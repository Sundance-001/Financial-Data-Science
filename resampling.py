# -*- coding: utf-8 -*-
"""
Created on Sat Aug 16 11:35:39 2025

@author: gh
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

filename = r"C:\Users\gh\Desktop\Financial Times Series\tr_eikon_eod_data.csv"
data = pd.read_csv(filename, parse_dates= True, index_col = 0)
weekly = data.resample('1W', label= 'right').last()
monthly_resample = data.resample('ME', label = 'right').last()
rets = np.log(data/ data.shift(1))
rets.cumsum().apply(np.exp).plot(figsize = (10,6), subplots = True)

