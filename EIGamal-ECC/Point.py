class Point:
    def __init__(self, x: int, y: int, is_inf = False):
        self.x = x
        self.y = y
        self.is_inf = is_inf

    def __repr__(self):
        if self.is_inf:
            return "O"
        return f"({self.x},{self.y})"
