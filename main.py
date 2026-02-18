ganho= float(input('Digite o valor total de ganhos esse mês: '))
guardar= float(input('Digite quantos % você quer guardar: '))

guardado= ganho*(guardar/100)
print(f'Você vai guardar {guardar:.2f}% de R${ganho:.2f} então ficaria um total de R${guardado:.2f}')
investir= ganho - guardado
pergunta= input(f'Você ainda tem R${investir:.2f} gostaria de fazer o investimento padrão do sistema (s/n): ')
if pergunta == 's': 
    investimentoemdebitos= 50
    investimentosemestudos= 20
    investimentosemgastos= 30
    ideb= investir*(investimentoemdebitos/100)
    iest= investir*(investimentosemestudos/100)
    igas= investir*(investimentosemgastos/100)
    final= ideb + iest + igas
    print(f'O sistema investiu 50% para débitos 20% para estudos 30% para gastos')
    print(f'Valor separado para débitos R${ideb:.2f}')
    print(f'Valor separado para estudos R${iest:.2f}')
    print(f'Valor separado para gastos R${igas:.2f}')
    print(f'Total do valor usado nos investimentos R${final}')
elif pergunta == 'n':
    print('Coloque 3 porcentagem que a somatória não ultrapasse 100%')
    investimentoemdebitos= float(input('Digite o valor da porcentagem que você quer separar para os débitos (0-100): '))
    investimentosemestudos= float(input('Digite o valor da porcentagem que você quer separar para os Estudos (0-100): '))
    investimentosemgastos= float(input('Digite o valor da porcentagem que você quer separar para os Gastos (0-100): '))
    ideb= investir*(investimentoemdebitos/100)
    iest= investir*(investimentosemestudos/100)
    igas= investir*(investimentosemgastos/100)
    final= ideb + iest + igas
    print(f'O sistema investiu {investimentoemdebitos:.2f}% para débitos {investimentosemestudos:.2f}% para estudos {investimentosemgastos:.2f}% para gastos')
    print(f'Valor separado para débitos R${ideb:.2f}')
    print(f'Valor separado para estudos R${iest:.2f}')
    print(f'Valor separado para gastos R${igas:.2f}')
    print(f'Total do valor usado nos investimentos R${final}')
else: print('O sistema não entende o caracter digitado por favor tente novamente!')
fim= input('Aperte Enter Para Finalizar...')
