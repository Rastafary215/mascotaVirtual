nombre = "Tanke"
energia = 100
felicidad = 100
print(f"Energía inicial de {nombre}, energía: {energia}, felicidad: {felicidad}")
while energia > 0:
    print("¿Qué quieres hacer:?")
    print("1.- Alimentar")
    print("2.- Jugar")
    print("3.- Ver estado de salud")
    print("4.- No hacer nada")
    opcion = input("Seleccione: ")
    if opcion == "1":
        energia = energia + 20
        felicidad = felicidad + 1
        print(f"Aliumentastew a {nombre}, está muy feliz contigo.. ")
    elif opcion == "2":
        energia = energia - 15
        felicidad = felicidad + 20
    elif opcion == "3":
        print("   /\__")
        print("  (   @\___")
        print("  /        0")
        print(" /    (____/")
        print(" /____/")
        print(f"Energía: {energia}")
        print(f"Felicidad: {felicidad}")
    elif opcion == "4":
        felicidad = felicidad - 20
        energia = energia - 5
        print(f"{nombre} esta muy aburrido....")
    else:
        print("Error de ingreso")