class vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"vector(x={self.x}, y={self.y})"

    def __add__(self, otro_vector):
        return vector(
            self.x + otro_vector.x,
            self.y + otro_vector.y
        )

    def __sub__(self, otro_vector):
        return vector(
            self.x - otro_vector.x,
            self.y - otro_vector.y
        )

    def __mul__(self, scalar: float):
        return vector(
            self.x * scalar,
            self.y * scalar
        )

    def __abs__(self):
        return (self.x**2 + self.y**2)**0.5

    def __eq__(self, otro_vector):
        if isinstance(otro_vector, str):
            return f"vector(x={float(self.x)}, y={float(self.y)})" == otro_vector
        elif not isinstance(otro_vector, vector):
            return NotImplemented
        return float(self.x) == float(otro_vector.x) and float(self.y) == float(otro_vector.y)

class punto:
    def __init__(self, coordenadas):
        pass

class ruta:
    pass

if __name__ == "__main__":
    pass
