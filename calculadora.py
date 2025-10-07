# Função do menu da calculadora
def menu():
    print('\n---- CALCULADORA ----')
    print('1. Adição')
    print('2. Subtração')
    print('3. Multiplicação')
    print('4. Divisão')
    print('5. Sair')

# Funções das operações
def adicao(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    return a / b

def calcular():
    while True:
        menu()

        escolha = int(input('Escolha a operação (1 a 5):'))

        if escolha == 5:
            print('Calculadora fechada')
            break

        # Tratar as exceções
        try: 
            num1 = float(input('Digite o primeiro número: '))
            num2 = float(input('Digite o segundo número: '))

            if escolha == 1:
                print(f'Resultado: {adicao(num1, num2)}')
            
            elif escolha == 2:
                print(f'Resultado: {subtracao(num1, num2)}')
            
            elif escolha == 3:
                print(f'Resultado: {multiplicacao(num1, num2)}')
            
            elif escolha == 4:
                print(f'Resultado: {divisao(num1, num2)}')
            
            else: 
                print('Opção inválida. Tente novamente.')

        except ValueError:
             print('Erro: Entrada inválida. Por favor, digite apenas números')

        except ZeroDivisionError:
             print('Erro: Divisão por zero não é permitida')

if __name__ == '__main__':
    calcular()