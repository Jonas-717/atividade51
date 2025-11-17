# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.

n = int(input("Digite um número : "))
c1 = None
c2 = None
c3 = None

if n % 2 == 0:
    c1 = "Par"
else: 
    c1 = "Ímpar"
if n % 5 == 0:
    c3 = "Múltiplo de 5"
else:
    c3 = "NÃO é múltiplo de 5"
if n < 0:
    c2 = "Negativo"
else:
    c2 = "Positivo"

print(f"{n} --> {c1}, {c2}, {c3}")