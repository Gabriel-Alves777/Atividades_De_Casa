distancia = float(input("Digite a distância percorrida (km): "))
litros = float(input("Digite a quantidade de litros consumidos: "))


lkm = litros / distancia
kml = distancia / litros

# Saída de dados
print(f"O consumo foi de: {lkm:.2f} litros/km")
print(f"O rendimento foi de: {kml:.2f} km/l")