
############# DEFINIÇÕES DAS CLASSES #######################

# Classe pai: Bolo

class Bolo:

    def __init__(self, agua, farinha, fermento, acucar):

        self.agua = agua
        self.farinha = farinha
        self.fermento = fermento
        self.acucar = acucar

    # Método para exibir os ingredientes básicos de todos os bolos

    def exibir_ingredientes(self):

        print('\n===== INGREDIENTES BÁSICOS DO BOLO =====')

        print(f'Água: {self.agua:.3f} kg')
        print(f'Farinha: {self.farinha:.3f} kg')
        print(f'Fermento: {self.fermento:.3f} kg')
        print(f'Açúcar: {self.acucar:.3f} kg')


# Classe filha: BoloChocolate
# Herda as características da classe Bolo

class BoloChocolate(Bolo):

    def __init__(self, agua, farinha, fermento, acucar, chocolate, cobertura):

        super().__init__(agua, farinha, fermento, acucar)

        self.chocolate = chocolate
        self.cobertura = cobertura

    # Método exclusivo do bolo de chocolate

    def exibir_ingredientes_chocolate(self):

        print('\n===== BOLO DE CHOCOLATE =====')

        self.exibir_ingredientes()

        print(f'Chocolate: {self.chocolate:.3f} kg')
        print(f'Cobertura de chocolate: {self.cobertura:.3f} kg')

        print('========================================')



# Classe filha: BoloBaunilha
# Herda as características da classe Bolo

class BoloBaunilha(Bolo):

    def __init__(self, agua, farinha, fermento, acucar, baunilha, cobertura):

        super().__init__(agua, farinha, fermento, acucar)

        self.baunilha = baunilha
        self.cobertura = cobertura

    # Método exclusivo do bolo de baunilha

    def exibir_ingredientes_baunilha(self):

        print('\n===== BOLO DE BAUNILHA =====')

        self.exibir_ingredientes()

        print(f'Baunilha: {self.baunilha:.3f} kg')
        print(f'Cobertura de baunilha: {self.cobertura:.3f} kg')

        print('========================================')


        # Classe filha: BoloFuba
        # Herda as características da classe Bolo

class BoloFuba(Bolo):

    def __init__(self, agua, farinha, fermento, acucar, goiabada, cobertura):

        super().__init__(agua, farinha, fermento, acucar)

        self.fuba = goiabada
        self.cobertura = cobertura

    # Método exclusivo do bolo de fuba

    def exibir_ingredientes_fuba(self):

        print('\n===== BOLO DE FUBA =====')

        self.exibir_ingredientes()

        print(f'fuba: {self.fuba:.3f} kg')
        print(f'Cobertura de goiabada: {self.cobertura:.3f} kg')

        print('========================================')


############# FIM - DEFINIÇÕES DAS CLASSES #######################


# ******* CORPO PRINCIPAL DO PROGRAMA - MAIN ***********************

# Instanciação do objeto BoloChocolate

bolo_chocolate = BoloChocolate(
    agua=0.500,
    farinha=1.000,
    fermento=0.020,
    acucar=0.300,
    chocolate=0.250,
    cobertura=0.200
)


# Instanciação do objeto BoloBaunilha

bolo_baunilha = BoloBaunilha(
    agua=0.600,
    farinha=0.900,
    fermento=0.025,
    acucar=0.350,
    baunilha=0.050,
    cobertura=0.150
)

# Instanciação do objeto Fuba

bolo_fuba = BoloFuba(
    agua=0.600,
    fuba=0.900,
    fermento=0.025,
    acucar=0.350,
    goiabada=0.050,
    cobertura=0.150
)
# Exibição dos ingredientes do bolo de chocolate

bolo_chocolate.exibir_ingredientes_chocolate()


# Exibição dos ingredientes do bolo de baunilha

bolo_baunilha.exibir_ingredientes_baunilha()

# Exibição dos ingredientes do bolo de fuba

bolo_fuba.exibir_ingredientes_fuba()



# ******* FIM - CORPO PRINCIPAL DO PROGRAMA - MAIN *****************
