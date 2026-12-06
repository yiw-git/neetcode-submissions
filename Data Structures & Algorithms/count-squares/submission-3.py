class CountSquares:

    def __init__(self):
        self.columns=defaultdict(Counter)

    def add(self, point: List[int]) -> None:
        x,y=point
        self.columns[x][y]+=1

    def count(self, point: List[int]) -> int:
        x,y=point
        answer=0
        
        for y2, vertical_count in self.columns[x].items():
            if y2==y:
                continue
            side=abs(y2-y)
        
            for x2 in (x+side, x-side):
                other_column=self.columns.get(x2,{})
                answer+=(vertical_count*other_column.get(y,0)*other_column.get(y2,0))
        return answer

#add is O1, count(point) is O(k) average, k is the number f diferent y values stored in  the query point's column.
#time is On, space On
                
