class Counter:
    def __init__(self):
        self.count = 0
        self.line_y = 300
        self.detected = set()

    def update(self, boxes):
        for i, (x, y, w, h) in enumerate(boxes):
            cy = y + h // 2

            if cy > self.line_y and i not in self.detected:
                self.count += 1
                self.detected.add(i)

        return self.count