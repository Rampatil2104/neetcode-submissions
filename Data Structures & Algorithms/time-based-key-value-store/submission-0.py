class TimeMap:
    #mapofmap
    def __init__(self):
        self.Map ={} #key list of [val,timestamp]


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.Map:
            self.Map[key] = []
        self.Map[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res, values = "",self.Map.get(key,[])
        #values return the entire row of mapofmap present
        l,r =0, len(values)-1
        while(l<=r):
            m = l+(r-l)//2
            if values[m][1]<=timestamp:
                res = values[m][0]
                l = m+1
            else:
                r = m-1
        return res

