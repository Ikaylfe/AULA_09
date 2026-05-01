# Atividade calculadora
# import os

from auxiliar.operacoes_basic_ import sum, sub,mult,div




#Principal
n1=int(input('Informe um número:  '))
n2=int(input('Informe um número:  '))


# os.system('cls') # função de limpeza de terminal

print('\n**** ESCOLHA A OPERAÇÃO *** \n[1]  - SOMA \n[2]  - SUBTRAÇÃO \n[3]  - MULTIPLICAÇÃO \n[4]  - DIVISÃO')

operacao=int(input('\n***Escolha uma opção***\n'))


match operacao:
    case 1:
        resposta=sum(n1,n2) # Nesse caso a resposta espera os valores definidos na função nesse exemplo n1 e n2 #
        # print(f'O resultado = {resposta}')
    case 2:
        resposta=sub(n1,n2)
    case 3:
        resposta=mult(n1,n2)
    case 4:
        resposta=div(n1,n2)
    case _:
    #Opção inválida
        resposta='Opção inválida!'
    
print(f'Resultado :   {resposta}')
