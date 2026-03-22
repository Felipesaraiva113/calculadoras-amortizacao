def linha_vazia():
    print()
def tracinhos():
    print('-'*30)
print('CALCULADORA SISTEMA DE AMORTIZAÇÃO SAC')
linha_vazia()
while True:
    sal_dev = float(input('\033[31msaldo devedor:\033[m '))
    parcelas = int(input('\033[32mquantidade de parcelas:\033[m '))
    prest = 0
    jur = 0
    amor = sal_dev/parcelas
    taxa = float(input('\033[36mtaxa de juros (%):\033[m '))/100
    linha_vazia()
    for i in range(1,parcelas+1): 
        jur = taxa * sal_dev
        sal_dev -= amor
        prest = amor+jur
        tracinhos()
        print(f'mês: {i}')
        print(f'prestação: {prest:.2f}')
        print(f'amortização: {amor:.2f}')
        print(f'juros: {jur:.2f}')
        print(f'saldo devedor: {sal_dev:.2f}')
    tracinhos()
    linha_vazia()
    resp = input('quer continuar? [s/n] ').lower().strip()
    if resp == 'n':
        break
    linha_vazia()


