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


