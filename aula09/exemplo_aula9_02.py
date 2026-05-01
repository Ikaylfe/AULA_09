from auxiliar.operacoes import dobro,triplo,quadrado,metade



n = int(input('informe um numero:\n '))

print('\n//////   MENU OPÇÕES   //////\n[1]-Dobro\n[2]-Triplo\n[3]-Quadrado\n[4]-Metade')
opcao=int(input('Escolha uma opção:\n  '))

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
    
print(f'Resultado :\n   {resposta}')


