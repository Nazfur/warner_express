import numpy as np
from bitarray import bitarray

class gen:
    def __init__(self, dato=None, **clave_valor):
        self.dato = dato
        self.influencia = clave_valor.get("influencia", 0)
        self.ID = clave_valor.get("ID", None)

        if self.ID == None: raise ValueError("No se ha implementado el ID para gen")

    def __repr__(self):
        return f"gen(dato={self.dato}, influencia={self.influencia})"


    def __gt__(self, valor_comparando):
        return self.influencia > valor_comparando.influencia if isinstance(valor_comparando, gen) else self.influencia > valor_comparando

    def __lt__(self, valor_comparando):
        return self.influencia < valor_comparando.influencia if isinstance(valor_comparando, gen) else self.influencia < valor_comparando

    def __ge__(self, valor_comparando):
        return self.influencia >= valor_comparando.influencia if isinstance(valor_comparando, gen) else self.influencia >= valor_comparando

    def __le__(self, valor_comparando):
        return self.influencia <= valor_comparando.influencia if isinstance(valor_comparando, gen) else self.influencia <= valor_comparando

    def __eq__(self, valor_comparando):
        return self.influencia == valor_comparando.influencia if isinstance(valor_comparando, gen) else self.influencia == valor_comparando


class cromosoma:
    tabla_de_referencia = np.array([])

    @property
    def longitud_de_tabla(self):
        return max(1, (len(self.tabla_de_referencia) - 1).bit_length())


    @property
    def ID(self):
        bits = self.longitud_de_tabla
        ID = bitarray('1' * len(self) + '0')

        for gen_id in self.cadena_de_genes:
            ID += bitarray(format(int(gen_id), f'0{bits}b'))

        if len(self) < self.longitud:
            ID += bitarray('0' * (bits * (self.longitud - len(self))))

        return ID

    @property
    def ID_texto(self):
        return self.ID.to01()


    def __init__(self, *genes, **clave_valor):
        self.cadena_de_genes = np.array([*genes])
        self.longitud = clave_valor.get("longitud", len(genes))

    def __repr__(self):
        return f"cromosoma({', '.join(map(str, self.cadena_de_genes))})"

    def __eq__(self, valor_comparando):
        return np.array_equal(self.cadena_de_genes, valor_comparando.cadena_de_genes)

    def __len__(self):
        return len(self.cadena_de_genes)

    def __add__(self, sumando):
        if isinstance(sumando, gen):
            return  cromosoma(*np.append(self.cadena_de_genes, sumando.ID))
        elif isinstance(sumando, tuple):
            return cromosoma(*np.append(self.cadena_de_genes, sumando))
        return cromosoma(*np.concatenate(self.cadena_de_genes, sumando))

    def __sub__(self, restando):

        nueva_cadena = self.cadena_de_genes.copy()

        if isinstance(restando, gen):

            id_gen = getattr(restando, "ID", getattr(restando, "id", None))

            if id_gen is None:
                raise ValueError("El gen no tiene un ID asignado.")

            posiciones = np.flatnonzero(nueva_cadena == id_gen)

            if posiciones.size == 0:
                raise ValueError(
                    f"No existe el gen con ID {id_gen} en el cromosoma."
                )

            nueva_cadena = np.delete(nueva_cadena, posiciones[0])

        elif isinstance(restando, tuple):

            for valor in restando:

                posiciones = np.flatnonzero(nueva_cadena == valor)

                if posiciones.size == 0:
                    raise ValueError(
                        f"No existe el valor {valor} en el cromosoma."
                    )

                nueva_cadena = np.delete(
                    nueva_cadena,
                    posiciones[0]
                )

        else:
            nueva_cadena = np.delete(nueva_cadena, restando)

        return cromosoma(*nueva_cadena)

    def __mul__(self, cromosoma_cruce):
        if not isinstance(cromosoma_cruce, cromosoma): raise ValueError("Cruzando con otro objeto que no es cromosoma")

        macho = self.cadena_de_genes
        hembra = cromosoma_cruce.cadena_de_genes
        tabla = self.tabla_de_referencia

        if len(macho) >= len(hembra):
            larga, corta = macho, hembra
        else:
            larga, corta = hembra, macho

        cadena_hija = [0] * len(corta)

        for indice in range(len(corta) // 2):

            segundo_indice = len(corta) - (indice + 1)

            cadena_hija[indice] = macho[indice] if tabla[macho[indice]] >= tabla[hembra[indice]] else hembra[indice]
            cadena_hija[segundo_indice] = macho[segundo_indice] if tabla[macho[segundo_indice]] >= tabla[hembra[segundo_indice]] else hembra[segundo_indice]

        if len(corta) % 2:
            indice = len(corta) // 2
            cadena_hija[indice] = macho[indice] if tabla[macho[indice]] >= tabla[hembra[indice]] else hembra[indice]

        if len(corta) != len(larga):
            cadena_hija.extend(larga[len(corta):])


        return cromosoma(*cadena_hija)

    @classmethod
    def desde_ID(cls, ID):

        bits = max(1, (len(cls.tabla_de_referencia) - 1).bit_length())

        cantidad_genes = 0

        while cantidad_genes < len(ID) and ID[cantidad_genes]:
            cantidad_genes += 1

        if cantidad_genes == len(ID):
            raise ValueError("ID inválido: falta el separador.")

        datos = ID[cantidad_genes + 1:]

        if len(datos) % bits != 0:
            raise ValueError("ID inválido: longitud binaria incorrecta.")

        longitud = len(datos) // bits

        if cantidad_genes > longitud:
            raise ValueError("ID inválido: número de genes incorrecto.")

        genes = [
            int(datos[i:i + bits].to01(), 2)
            for i in range(0, cantidad_genes * bits, bits)
        ]

        return cls(*genes, longitud=longitud)

