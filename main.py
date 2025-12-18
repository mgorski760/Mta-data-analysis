import numpy as np
import pandas as pd
from orgs import org

data = pd.read_csv('MTA_Daily_Ridership_Data__2020_-_2025.csv')

# Iterate through all columns store them by 'name' -> list of all values in order
cols = {}
for col in data.columns:
    cols[col] = data[col].tolist()

orgs = []
mta_subway = org('MTA Subway')
mta_subway.buildData(cols['Date'], cols['Subways: Total Estimated Ridership'])
orgs.append(mta_subway)

print(orgs[0].getYear(1))

mta_bus = org('MTA Bus') 
mta_bus.buildData(cols['Date'], cols['Buses: Total Estimated Ridership'])
orgs.append(mta_bus)









