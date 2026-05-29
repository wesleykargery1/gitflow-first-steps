peso = float(input())
altura = float(input())
idade = int(input())

bmr = 10 * peso + 6.25 * altura - 5 * idade + 5

print(f"{bmr:.1f}")