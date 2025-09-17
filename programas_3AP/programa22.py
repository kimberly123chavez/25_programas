#programa22
#kimberly chavez
ham=int(input("Cuantas hamburguesas se vendieron"))
ref=int(input("Cuantos refrescos se vendieron"))
cer=int(input("Cuantas cervezas se vendieron"))
ens=int(input("Cuantas ensaladas se vendieron"))
pos=int(input("Cuantos postres se vendieron"))
precios=ham*40+ref*20+cer*25+ens*35+pos*50
cant=ham+ref+cer+ens+pos
print("El precio de lo comprado fue de$",precios)
print("El numero en total de productos es de:", cant)