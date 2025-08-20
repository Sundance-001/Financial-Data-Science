# returns vs volatility
import numpy as np
import pandas as pd
import sys
sys.path.append(r"C:\Users\gh\Desktop\Financial Times Series")
from correlation import*
rets = np.log(data_cor / data_cor.shift(1))
rets.head()
rets.dropna(inplace = True)
rets.plot(subplots = True, figsize = (10,6))
# plotting with scatter matrix

pd.plotting .scatter_matrix(rets,
                            alpha = 0.5,
                            diagonal = 'hist',
                            hist_kwds= {'bins': 35},
                            figsize = (10,6))
# ordinary least squares regression OLS
# come back to this when doing regression 
reg = np.polyfit(rets['.SPX'], rets['.VIX'], deg = 1)
ax = rets.plot(kind = 'scatter', x = '.SPX', y = '.VIX', figsize = (10,6))
ax.plot(rets['.SPX'], np.polyval(reg, rets['.SPX']), 'r', lw = 2)