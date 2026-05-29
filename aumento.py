horas = float(input("Digite a quantidade de horas trabalhadas: "))
valor_hora = float(input("Digite o valor da hora trabalhada: R$ "))


salario_atual = horas * valor_hora

base_bonus = 1 + (horas ** 1.5) / (valor_hora ** 2.5)
salario_novo = base_bonus ** salario_atual


print("\n" + "=" * 50)
print("RESULTADO DO CÁLCULO")
print("=" * 50)
print(f"Horas trabalhadas: {horas:.2f}")
print(f"Valor por hora: R$ {valor_hora:.2f}")
print(f"Salário atual: R$ {salario_atual:.2f}")
print(f"Novo salário (com bônus): R$ {salario_novo:.2f}")
print("=" * 50)