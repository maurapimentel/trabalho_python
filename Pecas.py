
### Início da definição da classe 'Peca' ######################################

class Peca:

    # Função construtora da classe Peca

    def __init__(self, in_RegID: int, in_nome: str, in_fabricante: str, in_preco: float):

        self.RegId: int = in_RegID
        self.nome: str = in_nome
        self.fabricante: str = in_fabricante
        self.preco: float = in_preco

    # Método para mostrar os dados da peça

    def MostraReg(self):

        print()
        print(f'Registro #{self.RegId}')
        print(f'Nome da peça: {self.nome}')
        print(f'Fabricante: {self.fabricante}')
        print(f'Preço: R$ {self.preco:.2f}')
        print()


### FIM da definição da classe 'Peca' ########################################


# Início do Main ##############################################################

# Lista para armazenar os objetos da classe Peca

registro = ['zero']

Reg_ID = 0


while True:

    opcao = input(
        '\r\nSelecione uma ação: '
        '\r\n1 - Adicionar nova peça'
        '\r\n2 - Mostrar todas as peças registradas'
        '\r\n3 - Buscar peça pelo nome'
        '\r\n4 - Sair'
        '\r\n>>> '
    )

    # Opção 1 - Adicionar nova peça

    if opcao == '1':

        Reg_ID += 1

        nomeReg = input('Inserir o nome da peça: >> ')
        fabricanteReg = input('Inserir o fabricante: >> ')

        # Validação do preço para aceitar somente números

        while True:

            try:

                precoReg = float(
                    input('Inserir o preço da peça (R$): >> ').replace(',', '.')
                )

                if precoReg < 0:
                    print('O preço não pode ser negativo!')
                    continue

                break

            except ValueError:

                print('Inserir apenas números para o preço!')

        # Instanciação do objeto da classe Peca

        regPeca = Peca(
            in_RegID=Reg_ID,
            in_nome=nomeReg,
            in_fabricante=fabricanteReg,
            in_preco=precoReg
        )

        # Armazena o objeto na lista

        registro.append(regPeca)

        print('\nPeça cadastrada com sucesso!')

        regPeca.MostraReg()


    # Opção 2 - Mostrar todas as peças registradas

    elif opcao == '2':

        print('\n===== LISTA DE PEÇAS CADASTRADAS =====')

        if len(registro) == 1:

            print('Nenhuma peça cadastrada!')

        else:

            for peca in registro[1:]:

                peca.MostraReg()

        print('===== FIM DA LISTA =====')


    # Opção 3 - Buscar registro pelo nome da peça

    elif opcao == '3':

        nomeBusca = input('Digite o nome da peça que deseja buscar: >> ')

        encontrou = False

        for peca in registro[1:]:

            if peca.nome.lower() == nomeBusca.lower():

                peca.MostraReg()

                encontrou = True

        if not encontrou:

            print('\nPeça não encontrada!')


    # Opção 4 - Sair do programa

    elif opcao == '4':

        print('Encerrando sistema...')
        break


    # Opção inválida

    else:

        print('Opção inválida, tente novamente!')


# FIM do Main ##############################################################
