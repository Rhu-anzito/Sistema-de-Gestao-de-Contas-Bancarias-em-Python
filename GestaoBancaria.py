class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente!")
        else:
            self.saldo -= valor

    def __str__(self):
        return f"Conta de {self.titular}. Saldo: R$ {self.saldo:.2f}"


def main():
    conta_maria = ContaBancaria("Maria", 300)
    conta_henrique = ContaBancaria("Henrique")

    lista_contas = [conta_maria, conta_henrique]

    continua = "s"

    while continua == "s":
        conta = int(input("Número da conta [0 = Maria / 1 = Henrique]: "))

        while True:
            print("\n1. Depositar")
            print("2. Sacar")
            print("3. Consultar saldo")
            print("4. Sair")
            opcao = input("Opção: ")

            if opcao == "1":
                valor = float(input("Valor a depositar: "))
                lista_contas[conta].depositar(valor)

            elif opcao == "2":
                valor = float(input("Valor a sacar: "))
                lista_contas[conta].sacar(valor)

            elif opcao == "3":
                print(lista_contas[conta])

            elif opcao == "4":
                break

            else:
                print("Opção inválida!")

        continua = input("Realizar operações em outra conta? [s/n]: ")

    print("Até logo!")


if __name__ == "__main__":
    main()