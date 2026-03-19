# Calculadora para cálculo de consumo de energia elétrica inteligente
# Autor: Ana Cristina Ramos Alves

# Entrada
nome_aparelho = input("Digite o nome do aparelho (ex.: Geladeira): ")
potencia = float(input("Digite a potência do aparelho (em watts): "))
horas_dia = float(input("Digite o tempo médio de uso diário (em horas): "))

# Valor do kWh  (R$ 0,75 por kWh)
valor_kwh = 0.75

# Cálculo do consumo mensal (kWh)
consumo_mensal = (potencia * horas_dia * 30) / 1000

custo_mensal = consumo_mensal * valor_kwh

# Resultados
print("\n--- Cálculo --- ")
print(f"Aparelho: {nome_aparelho}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_mensal:.2f}")
print("\n")