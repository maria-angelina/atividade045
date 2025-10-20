# Controle de Temperatura de Servidores
# Leia 5 temperaturas e mostre a média delas.
# Use um laço para fazer as leituras e cálculos.
soma = 0
for i in range(1,6):
    temperatura = float(input(f"digite a temperatura do servidor{i}(C): "))
    soma += temperatura

    media = soma/5

print(f"a media das temperaturas é:{media:.2f}C")