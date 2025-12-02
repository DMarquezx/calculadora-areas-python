#calculadora_areas projeto de estudos

import time

def mostrar_menu():
    print('1. Calcular quadrado')
    print('2. Calcular retângulo')
    print('3. Calcular Círculo')
    print('4. Sair')

def calculadora_quadrado():
    lado = float(input('Digite o tamanho do lado (m):'))
    area = lado * lado
    time.sleep(2)
    print(f'A área do quadrado é: {area:.2f} m² ')

def calculadora_retangulo():
    base = float(input('Digite o tamanho da base (m)')) #calcolo da base
    altura = float(input('Digite o tamanho da Altura (m)')) #calculo da altura
    resultado = base * altura
    time.sleep(2)
    print(f'A área do retângulo é: {resultado:.2f} m²')

def calculadora_circulo():
    raio = float(input('Digite o Raio do círculo: '))
    resultado_circulo = 3.14 * raio * raio
    time.sleep(2)
    print(f'A área do círculo é: {resultado_circulo:.2f} m²')

while True:

    mostrar_menu()
    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        calculadora_quadrado()

    elif opcao == '2':
        calculadora_retangulo()

    elif opcao == '3':
        calculadora_circulo()

    elif opcao == '4':
        print('Encerrando o programa...')
        time.sleep(2)
        break

    else:
        print('Digite uma opção válida!')