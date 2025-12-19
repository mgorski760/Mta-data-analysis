import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from orgs import org


data = pd.read_csv('./data/MTA_Daily_Ridership_Data__2020_-_2025.csv')

# Iterate through all columns store them by 'name' -> list of all values in order
cols = {}
for col in data.columns:
    cols[col] = data[col].tolist()
orgs = []
mta_subway = org('MTA Subway')
mta_subway.buildData(cols['Date'], cols['Subways: Total Estimated Ridership'])
orgs.append(mta_subway)


mta_bus = org('MTA Bus') 
mta_bus.buildData(cols['Date'], cols['Buses: Total Estimated Ridership'])
orgs.append(mta_bus)

mta_lirr = org('Long Island Railroad')
mta_lirr.buildData(cols['Date'], cols['LIRR: Total Estimated Ridership'])
orgs.append(mta_lirr)

mta_mn = org('Metro North')
mta_mn.buildData(cols['Date'], cols['Metro-North: Total Estimated Ridership'])
orgs.append(mta_mn)

mta_sir = org('Staten Island Railway')
mta_sir.buildData(cols['Date'], cols['Staten Island Railway: Total Estimated Ridership'])

x, y = orgs[3].getYearlyData()
# orgs[3].printData()
plt.plot(x,y, marker="o")
plt.ticklabel_format(style='plain', axis='y') #set's the y values to non scientific notation

ax = plt.gca()
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))
plt.xticks(x)
plt.xticks(rotation=45)
plt.show()









