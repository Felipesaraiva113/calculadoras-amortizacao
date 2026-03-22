import sys
def linha_vazia():
    print()
def tracinhos():
    print('-'*30)
print('CALCULADORA SISTEMA DE AMORTIZAÇÃO PRICE')
linha_vazia()
while True:
    sal_dev = float(input('\033[31msaldo devedor:\033[m '))
    parcelas = int(input('\033[32mquantidade de parcelas:\033[m '))
    jur = 0
    taxa = float(input('\033[36mtaxa de juros (%):\033[m '))/100
    prest = sal_dev*((1+taxa)**parcelas*taxa)/((1+taxa)**parcelas-1)
    linha_vazia()
    for i in range(1,parcelas+1): 
        jur = taxa * sal_dev
        amor = prest - jur
        sal_dev -= amor
        tracinhos()
        print(f'mês: {i}')
        print(f'prestação: {prest:.2f}')
        print(f'amortização: {amor:.2f}')
        print(f'juros: {jur:.2f}')
        print(f'saldo devedor: {sal_dev:.2f}')
    tracinhos()
    linha_vazia()
    sys.stdout.flush()
    resp = str(input('quer continuar? [s/n] ')).lower().strip()
    if resp == 'n':
        break
    linha_vazia()
