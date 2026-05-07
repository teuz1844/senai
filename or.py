
estudante = input("vc é estudante? (sim/não)")

idoso = input("vc é idoso? (sim/não)")

gestante = input("vc é gestante? (sim/não)")

if estudante == "sim" or idoso == "sim" or gestante == "sim":
    print("ganhou desconto de 50% para o cinema ")
else:
    print("não ganhou desconto")