class MedianFinder:

    def __init__(self):
        self.maxH, self.minH = [], []
        
    def addNum(self, num: int) -> None:
        if self.minH and num > self.minH[0]:
            heapq.heappush(self.minH, num)
        else:
            heapq.heappush(self.maxH, -num)

        if len(self.minH) > len(self.maxH) + 1:
            val = heapq.heappop(self.minH)
            heapq.heappush(self.maxH, -val)
        if len(self.maxH) > len(self.minH) + 1:
            val = heapq.heappop(self.maxH)
            heapq.heappush(self.minH, -val)
    def findMedian(self) -> float:
        if len(self.maxH) > len(self.minH):
            return -1 * self.maxH[0]
        elif len(self.minH) > len(self.maxH):
            return self.minH[0]
        else:
            return float((-1 * self.maxH[0] + self.minH[0]) / 2)
        


        
        