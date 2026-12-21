from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:

        x1, y1 = point[0], point[1]
        res = 0

        for x2, y2 in self.points.keys():

            dx, dy = x2 - x1, y2 - y1

            if dx != 0 and (dx - dy == 0 or dx == -dy):

                p1 = (x2 - dx, y2)
                p2 = (x2, y2 - dy)

                if p1 in self.points and p2 in self.points:

                    res += self.points[(x2, y2)] * self.points[p1] * self.points[p2]

        return res
