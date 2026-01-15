import csv

#dicionário de gastos
gastos = []

print("Iniciando o Registro de Gastos")
print("Digite 'sair' no nome para encerrar.")

while True:
    nome_gasto = input("Nome do gasto: ")

    if nome_gasto.lower() == 'sair':
        break  # O 'break' quebra o loop e para a repetição

    valor_gasto = float(input("Valor do gasto (R$): ").replace(',', '.'))    
    
    gasto = {
        "nome": nome_gasto, 
        "valor": valor_gasto
    }
    gastos.append(gasto)

print("\nLista final de dados capturados:")

#análise
total = 0
maior_gasto_valor = 0
maior_gasto_nome = ""

for despesa in gastos:
    
    total = total + despesa["valor"]
    
    # 2. Verificando se é o maior gasto até agora
    if despesa['valor'] > maior_gasto_valor:
        maior_gasto_valor = despesa['valor']
        maior_gasto_nome = despesa['nome']

#Relatório Final
print(f"Número de gastos registrados: {len(gastos)}")
print(f"Total gasto: R$ {total:.2f}")
print(f"Maior despesa: {maior_gasto_nome} (R$ {maior_gasto_valor:.2f})")

print("\nSalvando seus dados...")

with open('meus_gastos.csv', 'w', newline='', encoding='utf-8-sig') as arquivo:
    escritor = csv.writer(arquivo, delimiter=';')

    #cabeçalho
    escritor.writerow(['Nome do Gasto', 'Valor (R$)'])

    #linhas de dados
    for despesa in gastos:
        valor_formatado = str(despesa['valor']).replace('.', ',')
        escritor.writerow([despesa['nome'], valor_formatado])

print("Pronto! Arquivo 'meus_gastos.csv' salvo com sucesso.")