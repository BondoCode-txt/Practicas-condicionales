und_picante = int(input("Escriba las unidades de scoville del chile consumido:"))

if und_picante <= 445000 and und_picante >= 200000:
    print("Es un chile habanero")

elif und_picante <= 200000 and und_picante >=100000:
    print("Es un chile chiltepin")

elif und_picante <= 100000 and und_picante >= 30000:
    print("Es un chile piquín")

elif und_picante <= 30000 and und_picante >= 23000:
    print("Es un chile de árbol")

elif und_picante <= 23000 and und_picante >= 5000:
    print("Es un chile serrano")

elif und_picante <= 5000 and und_picante >= 1000:
    print("Es un chile jalapeño")

else:
    print("Es un chile campana")