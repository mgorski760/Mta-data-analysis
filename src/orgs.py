import pandas as pd
import datetime as dt
class org:
    def __init__(self,name):
        self.name = name
        self.df = pd.DataFrame()
        self.mdf = pd.DataFrame()
        self.ydf = pd.DataFrame()
        
    
    def buildData(self, dates, ridership):
        Daily = {"dates": [],"ridership": []}
        Monthly = {"month": [], "ridership": []}
        Yearly = {"year": [], "ridership": []}
        rdr_m_cnt = 0
        rdr_y_cnt = 0
        #build daily ridership data
        for i, date in enumerate(dates): #temp and ridership have the same amount of data
            month = int(date[0:2])
            day = int(date[3:5])
            year = int(date[6:])
            
            Daily["dates"].append(dt.datetime(year, month, day))
            Daily["ridership"].append(ridership[i])
        
        self.df = pd.DataFrame(Daily)
        self.df = self.df.sort_values('dates')
        
        #Build Monthly Ridership data based on sorted daily data
        curr_year = self.df.loc[0, 'dates'].year
        curr_month = self.df.loc[0, 'dates'].month
        print(f"curr_year {curr_year} curr_month {curr_month}")
        
        for row in self.df.itertuples():
            if curr_month != row.dates.month:
                if curr_year != row.dates.year:
                    print(f"curr_year {curr_year} curr_month {curr_month}")
                    Monthly["month"].append(dt.datetime(curr_year, curr_month, 1))
                    Monthly["ridership"].append(rdr_m_cnt)
                    curr_year = row.dates.year
                    curr_month = row.dates.month
                    rdr_m_cnt = 0
                else:
                    Monthly["month"].append(dt.datetime(curr_year, curr_month, 1))
                    Monthly["ridership"].append(rdr_m_cnt)
                    curr_month = row.dates.month
                    rdr_m_cnt = 0
            else:
                rdr_m_cnt += row.ridership
        
        self.mdf = pd.DataFrame(Monthly)
        self.mdf = self.mdf.sort_values('month')
        
        #Build Yearly Ridership data based on sorted monthly data
        curr_year = self.mdf.loc[0, 'month'].year
        
        for row in self.mdf.itertuples():
            if curr_year != row.month.year:
                Yearly['year'].append(dt.datetime(curr_year,1,1))
                Yearly['ridership'].append(rdr_y_cnt)
                curr_year = row.month.year
                rdr_y_cnt = 0
                
            else:
                rdr_y_cnt += row.ridership
            
        self.ydf = pd.DataFrame(Yearly)
        self.ydf = self.ydf.sort_values('year')
        
        
    def printData(self):
        print(self.mdf)
    
    
    def getAllData(self):
        return self.df['dates'], self.df['ridership']
    
    def getMonthlyData(self):
        return self.mdf['month'], self.mdf['ridership']
    
    def getYearlyData(self):
        return self.ydf['year'], self.ydf['ridership']
    

