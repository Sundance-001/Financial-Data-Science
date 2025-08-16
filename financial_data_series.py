# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
filename = r"C:\Users\gh\Desktop\Financial Times Series\tr_eikon_eod_data.csv"
chart_dir = os.path.dirname(filename)
chart_path= os.path.join(chart_dir, 'Saved charts')
chart_folder = os.path.join(chart_path, 'trends')
os.makedirs(chart_folder, exist_ok= True)
data = pd.read_csv(filename, parse_dates= True, index_col = 0)
data.info()
data.head()
data.tail()
data.plot(figsize = (10,12), subplots = True)
plt.savefig(chart_folder)
# Reuters instrument code,  ric
instruments = ['Apple Stock', 'Microsoft Stock',
                       'Intel Stock', 'Amazon Stock', 'Goldman Sachs Stock',
                       'SPDR S&P 500 ETF Trust', 'S&P 500 Index',
                       'VIX Volatility Index', 'EUR/USD Exchange Rate',
                       'Gold Price', 'VanEck Vectors Gold Miners ETF',
                       'SPDR Gold Trust']
for ric, name in zip(data.columns, instruments):
    print("{:8s} | {}".format(ric, name))
# summary statistics
data.mean()
summary_statistics = pd.DataFrame(data.aggregate([min, np.mean, np.std, np.median, max]))
summary_statistics    
