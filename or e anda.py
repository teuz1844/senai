idade = int(input("digite sua idade: "))
condiçao_fisica = input("condição fisica boa? (sim/não)")
atestado_medico = input("você tem laudo médico? (sim/não)")

if idade >=18 and (condiçao_fisica or atestado_medico == "sim"):
    print("você pode jogar")
else:
    print("não pode jogar")