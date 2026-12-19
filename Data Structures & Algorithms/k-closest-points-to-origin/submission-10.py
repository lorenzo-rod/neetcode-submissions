import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        data = []

        def sq_distance(x, y):
            return x*x + y*y

        for i in range(k):
            x, y = points[i]
            data.append((sq_distance(x, y), x, y))

        heapq.heapify_max(data)

        for i in range(k, len(points)):
            x, y = points[i]
            dist = sq_distance(x, y)

            if dist < data[0][0]:
                heapq.heappop_max(data)
                heapq.heappush_max(data, (dist, x, y))
            
        return [[x, y] for _, x, y in data]
