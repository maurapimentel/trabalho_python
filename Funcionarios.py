### Início da definição da classe 'Funcionario' ######################################

# Criação da classe 'Funcionario'
# A classe sempre precisa ser iniciada pela instância de um objeto,
# pois sozinha e sem ser invocada em um objeto ela não faz nada!

class Funcionario:

    # Definição da função construtora da classe com parâmetros
    # a serem inseridos por ocasião da instância do objeto

    def __init__(self, in_RegID: int, in_nome: str, in_cargo: str, in_salario: int):

        self.RegId: int = in_RegID
        self.nome: str = in_nome
        self.cargo: str = in_cargo
        self.salario: int = in_salario

    def MostraReg(self):

        print()  # Pular uma linha
        print(f'Registro #{self.RegId}')
        print(f'O nome do funcionário é {self.nome}')
        print(f'O cargo do {self.nome} é {self.cargo}')
        print(f'O salário do {self.cargo} {self.nome} é ${self.salario}')
        print()  # Pular uma linha


### FIM da definição da classe 'Funcionario' ########################################


# Início do Main ####################################################################

# O corpo principal do programa onde começa a ser rodado

# Rotina para inserção dos dados dos funcionários

registro = ['zero']  # Lista para armazenar instâncias da classe Funcionario
                     # Iniciada com a string zero na posição 0 para não haver registro
                     # nessa posição

Reg_ID = 0  # Contador para gerar os novos objetos


while True:

    opcao = input(
        '\r\nSelecione uma ação: '
        '\r\n1 - Adicionar funcionário'
        '\r\n2 - Mostrar os registros existentes'
        '\r\n3 - Sair'
        '\r\n>>> '
    )

    if opcao == '1':

        Reg_ID += 1  # Prepara o contador de registro para o novo funcionário

        # Colocado while True: aqui para poder manter o programa
        # se o usuário assim desejar. Break se quiser sair.

        while True:

            nomeReg = input('Inserir o nome do funcionário: >> ')
            cargoReg = input('Inserir o cargo do funcionário: >> ')

            # Esse while True é para fazer voltar à pergunta do salário
            # caso a resposta não seja numérica.

            while True:

                try:

                    salarioReg = int(
                        input('Inserir o salario do funcionário: >> ')
                    )

                    break

                except:

                    print('Inserir apenas números')
                    continue

            # Instancia o objeto baseado na classe 'Funcionario',
            # passando os parâmetros informados pelos inputs e o ID de registro.
            # O objeto fica armazenado na lista registro, na posição Reg_ID.

            regFunc = Funcionario(
                in_RegID=Reg_ID,
                in_nome=nomeReg,
                in_cargo=cargoReg,
                in_salario=salarioReg
            )

            registro.append(regFunc)

            print(f'registro {registro}')

            registro[Reg_ID].MostraReg()  # Mostra o cadastro armazenado

            break  # Encerra o while interno e volta ao menu inicial

    
    elif opcao == '2':

        print('\n===== LISTA DE FUNCIONÁRIOS CADASTRADOS =====')

        if len(registro) == 1:

            print('Nenhum funcionário cadastrado!')

        else:

            for funcionario in registro[1:]:

                funcionario.MostraReg()

        print('===== FIM DA LISTA =====\n')
   

    elif opcao == '3':

        print('Encerrando sistema')

        break  # Sai do primeiro while True e encerra o programa

    else:

        # Se a opção for inválida, avisa o usuário e deixa o while True
        # começar novamente.

        print('Opção inválida, tente novamente !')


# FIM do Main ####################################################################

