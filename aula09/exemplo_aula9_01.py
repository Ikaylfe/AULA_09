def dobro(x):
    return x*2


def triplo(x):
    return x*3


def quadrado(x):
    return x*x


def metade(x):
    return x/2



n = int(input('informe um numero: '))

print('\n//////   MENU OPÇÕES   //////\n[1]-Dobro\n[2]-Triplo\n[3]-Quadrado\n[4]-Metade')
opcao=int(input('Escolha uma opção:  '))

match opcao:
    case 1:
        # Calcula dobro.
        resposta= dobro(n)
    case 2:
        # Calcula triplo.
        resposta= triplo(n)
    case 3:
        # Calcula quadrado.
        resposta= quadrado(n)
    case 4:
        # Calcula metade.
        resposta= metade(n)
    case _:
        #Opção inválida.
        print('Opção inválida!')
    
print(f'Resultado :   {resposta}')


