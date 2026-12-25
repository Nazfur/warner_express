class gen:
    def __init__(self, dato=None, **clave_valor):
        self.dato = dato
        self.influencia = clave_valor.get("influencia", 0)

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
    contador_ID = 0

    def __init__(self, *genes):
        self.identificador = cromosoma.contador_ID
        cromosoma.contador_ID += 1
        self.cadena_de_genes = genes

    def __repr__(self):
        return (
            f"cromosoma(ID={self.identificador}, "
            f"cadena_de_genes={self.cadena_de_genes})"
        )

    def __eq__(self, valor_comparando):
        return self.cadena_de_genes == valor_comparando.cadena_de_genes if isinstance(valor_comparando, cromosoma) else NotImplemented

    def __add__(self, sumando):
        if isinstance(sumando, gen):
            return cromosoma(*self.cadena_de_genes, sumando)

        return NotImplemented

    def __sub__(self, restando):
        if isinstance(restando, gen):
            indice = self.cadena_de_genes.index(restando)
            if indice == -1: return NotImplemented
            return cromosoma(*self.cadena_de_genes[:indice], *self.cadena_de_genes[indice + 1:])
        return NotImplemented

    def __len__(self):
        return len(self.cadena_de_genes)

    def __mul__(self, otro_cromosoma):
        if not isinstance(otro_cromosoma, cromosoma):
            return NotImplemented
        if len(self) != len(otro_cromosoma):
            raise ValueError("No se puede cruzar dos cromosoma con longitud diferente")

        return cromosoma(*( gen_self if gen_self.influencia >= gen_cromosoma.influencia else gen_cromosoma for gen_self, gen_cromosoma in zip(self.cadena_de_genes, otro_cromosoma.cadena_de_genes) ) )














