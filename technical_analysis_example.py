# -*- coding: utf-8 -*-
"""
Created on Wed Aug 20 10:13:40 2025

@author: gh
"""
import sys
sys.path.append(r"C:\Users\gh\Desktop\Financial Times Series") 
from rolling_stats import*
data['SMA 1'] = data[sym].rolling(window = 42).mean()
data['SMA 2'] = data[sym].rolling(window = 252).mean()
data[[sym, 'SMA 1', 'SMA 2']].plot(figsize= (10,6))
# implementing trading strategy
data.dropna(inplace = True)
data['positions'] = np.where(data['SMA 1']> data['SMA 2'], 1, -1)
ax = data[[sym, 'SMA 1', 'SMA 2', 'positions']].plot(figsize= (10,6), secondary_y = 'positions') 
ax.get_legend().set_bbox_to_anchor((0.25, 0.85))

