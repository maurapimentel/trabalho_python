
### Início da definição da classe 'ContaBancaria' ##############################

class ContaBancaria:

    # Método construtor da classe

    def __init__(self, in_saldo: float, in_titular: str):

        self.saldo: float = in_saldo
        self.titular: str = in_titular

    # Método para depositar dinheiro na conta

    def depositar(self, valor: float):

        if valor > 0:

            self.saldo += valor

            print('\nDepósito realizado com sucesso!')

        else:

            print('\nO valor do depósito deve ser maior que zero!')

    # Método para sacar dinheiro da conta

    def sacar(self, valor: float):

        if valor <= 0:

            print('\nO valor do saque deve ser maior que zero!')

        elif self.saldo >= valor:

            self.saldo -= valor

            print('\nSaque realizado com sucesso!')

        else:

            print('\nSaldo insuficiente! Saque não pode ser realizado.')

    # Método para mostrar os dados da conta

    def mostrar_saldo(self):

        print()
        print('===== DADOS DA CONTA BANCÁRIA =====')
        print(f'Titular: {self.titular}')
        print(f'Saldo atual: R$ {self.saldo:.2f}')
        print('===================================')
        print()


### FIM da definição da classe 'ContaBancaria' ###############################


# Início do Main #############################################################

# Entrada dos dados do titular e saldo inicial

titularReg = input('Digite o nome do titular da conta: >> ')

while True:

    try:

        saldoReg = float(
            input('Digite o saldo inicial da conta (R$): >> ').replace(',', '.')
        )

        if saldoReg < 0:

            print('O saldo inicial não pode ser negativo!')

        else:

            break

    except ValueError:

        print('Digite um valor numérico válido!')


# Instanciação do objeto da classe ContaBancaria

conta = ContaBancaria(
    in_saldo=saldoReg,
    in_titular=titularReg
)


# Menu principal

while True:

    opcao = input(
        '\r\nSelecione uma ação: '
        '\r\n1 - Depositar'
        '\r\n2 - Sacar'
        '\r\n3 - Mostrar saldo'
        '\r\n4 - Sair'
        '\r\n>>> '
    )

    # Opção 1 - Depositar

    if opcao == '1':

        while True:

            try:

                valor = float(
                    input('Digite o valor do depósito (R$): >> ').replace(',', '.')
                )

                break

            except ValueError:

                print('Digite um valor numérico válido!')

        conta.depositar(valor)

        conta.mostrar_saldo()


    # Opção 2 - Sacar

    elif opcao == '2':

        while True:

            try:

                valor = float(
                    input('Digite o valor do saque (R$): >> ').replace(',', '.')
                )

                break

            except ValueError:

                print('Digite um valor numérico válido!')

        conta.sacar(valor)

        conta.mostrar_saldo()


    # Opção 3 - Mostrar saldo

    elif opcao == '3':

        conta.mostrar_saldo()


    # Opção 4 - Sair

    elif opcao == '4':

        print('Encerrando sistema...')
        break


    # Opção inválida

    else:

        print('Opção inválida, tente novamente!')


# FIM do Main #############################################################
