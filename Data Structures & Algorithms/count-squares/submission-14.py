from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        x1, y1 = point[0], point[1]
        res = 0

        for p2 in self.points:

            x2, y2 = p2
            dx, dy = x2 - x1, y2 - y1

            if dx != 0 and abs(dx) == abs(dy):

                p3 = (x1 + dx, y1)
                p4 = (x1, y1 + dy)

                if p3 in self.points and p4 in self.points:

                    res += self.points[p2] * self.points[p3] * self.points[p4]

        return res
