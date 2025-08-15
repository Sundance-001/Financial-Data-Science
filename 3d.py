# -*- coding: utf-8 -*-
"""
Created on Fri Aug 15 16:19:54 2025

@author: gh
"""
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import axes3d
from mpl_toolkits.mplot3d import Axes3D  
import pandas as pd
strike =  np.linspace(50,150,24)
ttm = np.linspace(0.5,2.5, 24)
strike, ttm = np.meshgrid(strike, ttm)
strike[:2].round(1)
iv = (strike-100)**2 / (100*strike) / ttm # implied volatility
iv[:5, :3]

# plotting

fig = plt.figure(figsize=(6, 6))

# ax = fig.gca(projection='3d')  
# surf = ax.plot_surface(strike, ttm, iv, rstride=2, cstride=2,
# cmap=plt.cm.coolwarm, linewidth=0.5,
# antialiased=True)  
# ax.set_xlabel('strike')  
# ax.set_ylabel('time-to-maturity')  
# ax.set_zlabel('implied volatility')  
# fig.colorbar(surf, shrink=0.5, aspect=5);
# fig = plt.figure(figsize=(10, 6))

ax = fig.add_subplot(111, projection='3d')
ax.view_init(30, 60)  
ax.scatter(strike, ttm, iv, zdir='z', s=25,
c='b', marker='^')  
ax.set_xlabel('strike')
ax.set_ylabel('time-to-maturity')
ax.set_zlabel('implied volatility')