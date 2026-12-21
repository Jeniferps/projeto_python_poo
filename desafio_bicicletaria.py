class Bicicleta:
    def __init__(self, cor, modelo, ano, valor, aro=26, marcha=1):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor
        self.aro = aro
        self.marcha = marcha

    def trocar_marcha(self, num_marcha):
        print("Trocando a marcha...")
        if num_marcha > self.marcha:
            print("A marcha esta trocada!")
        else:
            print("Não foi possivel trocar a marcha!")
    
    def buzinar(self):
        print("Biii Biiii")

    def parar(self):
        print("Parando a bicicleta...")
        print("Bicicleta parada.")

    def correr(self):
        print ("Vrummmm...")

    def get_cor(self):
        return self.cor

    #def __str__(self):
        return f" Bicicleta: {self.modelo}, cor: {self.cor}, ano: {self.ano}, valor; {self.valor}"

    def __str__(self):
        return f"{self.__class__.__name__}: {", ".join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"


b1= Bicicleta("vermelha", "caloi", 1999, 800)
b1.trocar_marcha(2)
print(b1)
print(b1.get_cor())
b1.buzinar()
b1.correr()
b1.parar()
print(b1.cor)
b2= Bicicleta("azul", "monark", 2005, 1200)
Bicicleta.buzinar(b2)