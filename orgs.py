from collections import defaultdict

class org:
    def __init__(self,name):
        self.name = name
        self.ridership = defaultdict(lambda: defaultdict(dict))
        
    
    def buildData(self, dates, ridership):
        temp = {}
        for i, date in enumerate(dates): #temp and ridership have the same amount of data
            month = date[:2]
            day = date[3:5]
            year = date[6:]
            curr_riders = ridership[i]
            self.ridership[year][month][day] = curr_riders
            
    def printData(self):
        print(self.ridership)
        
    def getYear(self, year):
        if self.ridership[year] is None:
            raise KeyError("Attempted to retreive a year not within org's dataset")
        else:
            return self.ridership[year]['01']