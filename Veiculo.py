
############# DEFINIÇÕES DAS CLASSES #######################

# Classe pai: Veiculo

class Veiculo:

    def __init__(self, marca, modelo):

        self.marca = marca
        self.modelo = modelo

    # Método de exibição da classe Veiculo

    def exibir_info_veiculo(self):

        return f"Veículo: {self.marca} {self.modelo}"


# Classe filha: Carro
# Herda as características da classe Veiculo

class Carro(Veiculo):

    def __init__(self, marca, modelo, cor):

        Veiculo.__init__(self, marca, modelo)

        # CUIDADO!
        # Se usar o nome da classe pai,
        # precisa colocar o 'self' nos parâmetros!

        self.cor = cor

    # Método de exibição da classe Carro

    def exibir_info_carro(self):

        return f"Carro: {self.marca} {self.modelo} {self.cor}"


# Classe filha: Moto
# Também herda as características da classe Veiculo

class Moto(Veiculo):

    def __init__(self, marca, modelo, cilindrada):

        super().__init__(marca, modelo)

        # CUIDADO!
        # Se usar o 'super()',
        # NÃO PODE colocar o 'self' nos parâmetros!

        self.cilindrada = cilindrada

    # Método de exibição da classe Moto

    def exibir_info_moto(self):

        return f"Moto: {self.marca} {self.modelo}, Cilindrada: {self.cilindrada}cc"


############# FIM - DEFINIÇÕES DAS CLASSES #######################


# ******* CORPO PRINCIPAL DO PROGRAMA - MAIN ***********************

# Objeto 'carro' instanciado com base na classe Carro

carro = Carro(
    marca="Toyota",
    modelo="Corolla",
    cor="Azul"
)

# Objeto 'moto' instanciado com base na classe Moto

moto = Moto(
    marca="Honda",
    modelo="CBR600RR",
    cilindrada=600
)


# Método da classe Veiculo chamado pelo objeto carro

# Saída -> Veículo: Toyota Corolla

print(carro.exibir_info_veiculo())


# Método da classe Veiculo chamado pelo objeto moto

# Saída -> Veículo: Honda CBR600RR

print(moto.exibir_info_veiculo())


# Método da classe Carro chamado pelo objeto carro

# Saída -> Carro: Toyota Corolla Azul

print(carro.exibir_info_carro())


# Método da classe Moto chamado pelo objeto moto

# Saída -> Moto: Honda CBR600RR, Cilindrada: 600cc

print(moto.exibir_info_moto())


# ******* FIM - CORPO PRINCIPAL DO PROGRAMA - MAIN *****************
