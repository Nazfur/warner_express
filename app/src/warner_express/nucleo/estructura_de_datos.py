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
    def __init__(self, coordenadas):
        self.coordenadas = coordenadas
        self.puntos_conectados = []

    def __repr__(self):
        return f"punto: {self.coordenadas}"

    def __le__(self, punto):
        if isinstance(punto, punto_grafo):
            return punto in self.puntos_conectados
        return NotImplemented

    def __add__(self, sumando):
        if isinstance(sumando, punto_grafo):
            if self <= sumando: return None
            self.puntos_conectados.append(sumando)
            sumando.puntos_conectados.append(self)

    def __sub__(self, restando):
        if isinstance(restando, punto_grafo):
            if not (self <= sumando): return None
            self.puntos_conectados.remove(restando)
            restando.puntos_conectados.remove(self)



    def camino_corto(inicio, final, mapa):
        distancia_minima = abs(inicio.coordenadas) - abs(final.coordenadas)
        ruta_corta = [inicio]

        def punto_mas_corto(punto_a, punto_b):
            distancia_del_punto_a = abs(abs(punto_a.coordenadas) - abs(final.coordenadas))
            distancia_del_punto_b = abs(abs(punto_b.coordenadas) - abs(final.coordenadas))

            if distancia_del_punto_a > distancia_del_punto_b:
                return punto_b

            return punto_a

        def recorrer_punto(punto):

            recorrido = punto.puntos_conectados[:]
            extra = False

            if len(recorrido) == 1: return punto.puntos_conectados[0]
            if len(recorrido) == 0: return None

            if len(recorrido) % 2: extra = recorrido.pop()

            while len(recorrido) != 1:
                primera_mitad = recorrido[:len(recorrido) // 2]
                segunda_mitad = recorrido[len(recorrido) // 2:]

                recorrido = list(map(punto_mas_corto, primera_mitad, segunda_mitad))

            if extra: recorrido[0] = punto_mas_corto(recorrido[0], extra)

            return recorrido[0]

        while not (ruta_corta[-1] <= final):
            ruta_corta.append(recorrer_punto(ruta_corta[-1]))

        return ruta_corta + [final]


if __name__ == "__main__":

        # Crear puntos
    a = punto_grafo(vector(0, 0))
    b = punto_grafo(vector(2, 2))
    c = punto_grafo(vector(2, -2))
    d = punto_grafo(vector(4, 3))
    e = punto_grafo(vector(4, 0))
    f = punto_grafo(vector(6, 2))
    g = punto_grafo(vector(8, 0))

    # Lista de puntos del mapa
    mapa = [a, b, c, d, e, f, g]

    # Crear conexiones bidireccionales
    conexiones = [
        (a, b),
        (a, c),
        (b, d),
        (b, e),
        (c, e),
        (d, f),
        (d, e),
        (e, f),
        (f, g)
    ]

    for origen, destino in conexiones:
        origen + destino

    ruta = punto_grafo.camino_corto(a, g, mapa)

    assert ruta == [a, b, d, f, g]

