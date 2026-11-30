
### Início da definição da classe 'Aluno' ######################################

class Aluno:

    # Método construtor da classe Aluno

    def __init__(self, in_RegID: int, in_nome: str, in_idade: int, in_curso: str):

        self.RegId: int = in_RegID
        self.nome: str = in_nome
        self.idade: int = in_idade
        self.curso: str = in_curso

    # Método para mostrar as informações do aluno

    def mostrar_info(self):

        print()
        print(f'Registro #{self.RegId}')
        print(f'Nome do aluno: {self.nome}')
        print(f'Idade: {self.idade} anos')
        print(f'Curso: {self.curso}')
        print()

    # Método para alterar os dados do aluno

    def setData(self, in_nome: str, in_idade: int, in_curso: str):

        self.nome = in_nome
        self.idade = in_idade
        self.curso = in_curso

    # Método para receber os dados do objeto

    def getData(self):

        return self.nome, self.idade, self.curso


### FIM da definição da classe 'Aluno' ########################################


# Início do Main ##############################################################

# Lista para armazenar os objetos da classe Aluno

registro = ['zero']

Reg_ID = 0


while True:

    opcao = input(
        '\r\nSelecione uma ação: '
        '\r\n1 - Cadastrar aluno'
        '\r\n2 - Mostrar todos os alunos'
        '\r\n3 - Alterar dados de um aluno'
        '\r\n4 - Sair'
        '\r\n>>> '
    )

    # Opção 1 - Cadastrar aluno

    if opcao == '1':

        Reg_ID += 1

        nomeReg = input('Digite o nome do aluno: >> ')

        # Validação da idade

        while True:

            try:

                idadeReg = int(input('Digite a idade do aluno: >> '))

                if idadeReg <= 0:
                    print('A idade deve ser maior que zero!')
                    continue

                break

            except ValueError:

                print('Digite uma idade válida!')

        cursoReg = input('Digite o curso do aluno: >> ')

        # Instanciação do objeto da classe Aluno

        regAluno = Aluno(
            in_RegID=Reg_ID,
            in_nome=nomeReg,
            in_idade=idadeReg,
            in_curso=cursoReg
        )

        # Armazena o objeto na lista

        registro.append(regAluno)

        print('\nAluno cadastrado com sucesso!')

        regAluno.mostrar_info()


    # Opção 2 - Mostrar todos os alunos cadastrados

    elif opcao == '2':

        print('\n===== LISTA DE ALUNOS CADASTRADOS =====')

        if len(registro) == 1:

            print('Nenhum aluno cadastrado!')

        else:

            for aluno in registro[1:]:

                aluno.mostrar_info()

        print('===== FIM DA LISTA =====')


    # Opção 3 - Alterar dados de um aluno

    elif opcao == '3':

        if len(registro) == 1:

            print('\nNenhum aluno cadastrado para alterar!')

        else:

            try:

                idBusca = int(input('Digite o número do registro do aluno: >> '))

                encontrou = False

                for aluno in registro[1:]:

                    if aluno.RegId == idBusca:

                        encontrou = True

                        print('\nDados atuais do aluno:')
                        aluno.mostrar_info()

                        print('Digite os novos dados do aluno:')

                        novoNome = input('Novo nome: >> ')

                        # Validação da nova idade

                        while True:

                            try:

                                novaIdade = int(input('Nova idade: >> '))

                                if novaIdade <= 0:
                                    print('A idade deve ser maior que zero!')
                                    continue

                                break

                            except ValueError:

                                print('Digite uma idade válida!')

                        novoCurso = input('Novo curso: >> ')

                        # Altera os dados usando o método setData()

                        aluno.setData(
                            in_nome=novoNome,
                            in_idade=novaIdade,
                            in_curso=novoCurso
                        )

                        print('\nCadastro alterado com sucesso!')

                        # Recebe os dados do objeto usando getData()

                        nome, idade, curso = aluno.getData()

                        print('\nDados recebidos pelas variáveis:')
                        print(f'Nome: {nome}')
                        print(f'Idade: {idade}')
                        print(f'Curso: {curso}')

                        # Mostra o cadastro atualizado

                        print('\nCadastro atualizado:')
                        aluno.mostrar_info()

                        break

                if not encontrou:

                    print('\nRegistro de aluno não encontrado!')

            except ValueError:

                print('Digite um número de registro válido!')


    # Opção 4 - Sair do programa

    elif opcao == '4':

        print('Encerrando sistema...')
        break


    # Opção inválida

    else:

        print('Opção inválida, tente novamente!')


# FIM do Main ##############################################################
