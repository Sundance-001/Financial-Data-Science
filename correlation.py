import numpy as np
import pandas as pd
import sys
sys.path.append(r"C:\Users\gh\Desktop\Financial Times Series")
from ols_regression import*
# correlation betweeen vix and .spx, volatilty index and s&p500 index

filename = r"C:\Users\gh\Desktop\Financial Times Series\tr_eikon_eod_data.csv"
raw = pd.read_csv(filename, parse_dates= True, index_col = 0
                  )
data_cor = raw[['.SPX', '.VIX']].dropna()
data_cor.head()
data_cor.plot(subplots = True, figsize = (10,6))
data_cor.loc[:  '2012-12-31'].plot(secondary_y = '.VIX', figsize = (10,6) )
# volatility spikes when stocks fall

# direct measurement of correlation
rets.corr() # correlation matrix
ax = rets['.SPX'].rolling(window = 252).corr(rets['.VIX']).plot(figsize= (10,6))
ax.axhline(rets.corr().iloc[0,1], c = 'r')
