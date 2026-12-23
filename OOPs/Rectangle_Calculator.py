class Rectangle:
    def length(self,length):
        self.length=length
        return self.length
    def breadth(self,breath):
        self.breadth=breadth
        return self.breadth
    def cal_area(self):
        self.area=self.length*self.breadth
    def cal_peri(self):
        self.perimeter=2 * (length + breadth)
    def display(self):
        print("Length of Rectangle : ",self.length)
        print("Breadth of Rectangle : ",self.breadth)
        print("Area : ",self.area)
        print("Perimeter : ",self.perimeter)