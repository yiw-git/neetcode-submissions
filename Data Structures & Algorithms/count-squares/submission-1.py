from collections import Counter, defaultdict

class CountSquares:
    def __init__(self):
        self.columns = defaultdict(Counter)

    def add(self, point):
        x, y = point
        self.columns[x][y] += 1

    def count(self, point):
        x, y = point
        answer = 0

        # 枚举与查询点在同一条竖线上的点
        for y2, vertical_count in self.columns[x].items():
            if y2 == y:
                continue  # 边长不能为 0

            side = abs(y2 - y)

            # 分别检查左边和右边的正方形
            for x2 in (x - side, x + side):
                other_column = self.columns.get(x2, {})
                answer += (
                    vertical_count
                    * other_column.get(y, 0)
                    * other_column.get(y2, 0)
                )

        return answer