class vector:
    def __init__(self, x: float, y: float):
        self.x = float(x)
        self.y = float(y)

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
    def __init__(self, coordenadas, estructura, duracion):
        self.coordenadas = coordenadas if isinstance(coordenadas, vector) else vector(0, 0)
        self.estructura = estructura if isinstance(estructura, str) else ""
        self.duracion = duracion if isinstance(duracion, int) else 0

    def __repr__(self):
        return f"punto(coordenadas={self.coordenadas}, estructura={self.estructura}, duracion={self.duracion} minutos)"

    def __eq__(self, valor_comparado):
        if isinstance(valor_comparado, str):
            return f"punto(coordenadas={self.coordenadas}, estructura={self.estructura}, duracion={self.duracion} minutos)" == valor_comparado
        elif isinstance(valor_comparado, punto):
            return self.coordenadas == valor_comparado.coordenadas and self.estructura == valor_comparado.estructura and self.duracion == valor_comparado.duracion
        return NotImplemented

class ruta: #Obsoleto
    def __init__(self, *ruta, **clave_valor):
        self.ruta = ruta

    def __repr__(self):
        representacion = ""
        for punto in self.ruta:
            representacion += f"{punto.coordenadas}" if representacion == "" else f", {punto.coordenadas}"
        return f"ruta({representacion})"

    def __len__(self):
        return len(self.ruta)

    def __eq__(self, valor_comparado):
        if isinstance(valor_comparado, str):
            return f"{self}" == valor_comparado
        elif isinstance(valor_comparado, ruta):
            return self.ruta == valor_comparado.ruta

        return NotImplemented

    def __add__(self, sumando):
        if isinstance(sumando, punto):
            return ruta(*self.ruta, sumando)
        elif isinstance(sumando, ruta):
            return ruta(*self.ruta, *sumando.ruta)

    def __sub__(self, restador):
        if isinstance(restador, punto):
            indice = self.ruta.index(restador)
            if indice == -1: return NotImplemented
            return ruta(*self.ruta[:indice], *self.ruta[indice + 1:])
        elif isinstance(restador, ruta):
            resultado_de_ruta_final = self
            for punto_de_restador in restador.ruta:
                resultado_de_ruta_final -= punto_de_restador
            return resultado_de_ruta_final
        elif isinstance(restador, tuple):
            inicio, fin = restador
            return ruta(*(self.ruta[:inicio] + self.ruta[fin + 1:]))




class punto_grafo:
    def __init__(self, ID, coordenadas):
        self.ID = ID
        self.coordenadas = coordenadas
        self.puntos_conectados = set()

    def __le__(self, punto):
        if isinstance(punto, punto_grafo):
            if punto.ID not in self.puntos_conectados:
                return self.ID in punto.puntos_conectados
            return True
        return NotImplemented

    def __add__(self, sumando):
        if isinstance(sumando, punto_grafo):
            self.puntos_conectados.add(sumando.ID)
            return self
        return NotImplemented

    def __sub__(self, restando):
        if isinstance(restando, punto_grafo):
            self.puntos_conectados.discard(restando.ID)
            return self
        return NotImplemented

if __name__ == "__main__":
    mapa = []
    a = punto_grafo(0, vector(0, 0))
    b = punto_grafo(1, vector(0, 10))
    c = punto_grafo(2, vector(10, 10))

    a + b
    a + b
    a + c

    c + b

    print(a <= b)
    print(b <= a)
    print(c <= c)
    print(c <= a)

    mapa = [a, b, c]
