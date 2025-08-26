print("Bienvenido a la tienda del señor juan")

edad = input("Por favor, ingresa tu edad: ")
if edad == "0" or edad == "1" or edad == "2" or edad == "3" or edad == "4" or edad == "5" or edad == "6" or edad == "7" or edad == "8" or edad == "9" or edad == "10" or edad == "11" or edad == "12" or edad == "13" or edad == "14" or edad == "15" or edad == "16" or edad == "17" or edad == "18" or edad == "19" or edad == "20" or edad == "21" or edad == "22" or edad == "23" or edad == "24" or edad == "25" or edad == "26" or edad == "27" or edad == "28" or edad == "29" or edad == "30" or edad == "31" or edad == "32" or edad == "33" or edad == "34" or edad == "35" or edad == "36" or edad == "37" or edad == "38" or edad == "39" or edad == "40" or edad == "41" or edad == "42" or edad == "43" or edad == "44" or edad == "45" or edad == "46" or edad == "47" or edad == "48" or edad == "49" or edad == "50" or edad == "51" or edad == "52" or edad == "53" or edad == "54" or edad == "55" or edad == "56" or edad == "57" or edad == "58" or edad == "59" or edad == "60" or edad == "61" or edad == "62" or edad == "63" or edad == "64" or edad == "65" or edad == "66" or edad == "67" or edad == "68" or edad == "69" or edad == "70" or edad == "71" or edad == "72" or edad == "73" or edad == "74" or edad == "75" or edad == "76" or edad == "77" or edad == "78" or edad == "79" or edad == "80" or edad == "81" or edad == "82" or edad == "83" or edad == "84" or edad == "85" or edad == "86" or edad == "87" or edad == "88" or edad == "89" or edad == "90" or edad == "91" or edad == "92" or edad == "93" or edad == "94" or edad == "95" or edad == "96" or edad == "97" or edad == "98" or edad == "99" or edad == "100":
    edad = int(edad)
else:
    print("Edad no válida.")
    exit()

genero = input("Ingresa tu género (masculino/femenino): ")
if genero != "masculino" and genero != "femenino":
    print("Género no válido.")
    exit()

if edad < 17:
    grupo = "niño"
elif edad >= 1 and edad < 25:
    grupo = "adolescente"
elif edad >=25 :
    grupo = "adulto mayor"
else:
    grupo = "adulto"

if grupo == "adulto":
    print("Solo tenemos productos para niños, adolescentes y adultos mayores.")
    exit()

if grupo == "niño" and genero == "masculino":
    productos = [
        "Carro de juguete", "Lego", "Balón de fútbol", "Pistola de agua", "Muñeco de acción",
        "Rompecabezas", "Dinosaurio de juguete", "Juego de memoria", "Patineta", "Cochecito",
        "Set de pintura", "Pelota saltarina", "Libro ilustrado", "Camión de bomberos", "Yo-yo"
    ]
    descripciones = [
        "Carro a control remoto con luces LED.",
        "Caja de bloques de construcción Lego.",
        "Balón de fútbol tamaño infantil.",
        "Pistola de agua de gran alcance.",
        "Figura de superhéroe articulada.",
        "Rompecabezas de 100 piezas.",
        "Figura de dinosaurio realista.",
        "Cartas para ejercitar la memoria.",
        "Patineta pequeña para niños.",
        "Cochecito de carreras de juguete.",
        "Kit de acuarelas y pinceles.",
        "Pelota grande para saltar.",
        "Libro con ilustraciones coloridas.",
        "Camión de bomberos de juguete.",
        "Yo-yo clásico de plástico."
    ]
elif grupo == "niño" and genero == "femenino":
    productos = [
        "Muñeca", "Set de té", "Lego Friends", "Balón de voleibol", "Peluche",
        "Rompecabezas", "Juego de memoria", "Patines", "Cochecito de muñecas", "Set de pintura",
        "Libro ilustrado", "Cuerda para saltar", "Casa de muñecas", "Kit de manualidades", "Yo-yo"
    ]
    descripciones = [
        "Muñeca con vestido y accesorios.",
        "Juego de té de juguete.",
        "Caja de bloques Lego Friends.",
        "Balón de voleibol infantil.",
        "Osito de peluche suave.",
        "Rompecabezas de princesas.",
        "Cartas para ejercitar la memoria.",
        "Patines ajustables para niñas.",
        "Cochecito para muñecas.",
        "Kit de acuarelas y pinceles.",
        "Libro con ilustraciones coloridas.",
        "Cuerda de saltar con manijas.",
        "Casa de muñecas de madera.",
        "Materiales para crear manualidades.",
        "Yo-yo clásico de plástico."
    ]
elif grupo == "adolescente" and genero == "masculino":
    productos = [
        "Audífonos", "Balón de baloncesto", "Videojuego", "Reloj deportivo", "Mochila",
        "Camiseta", "Libro de aventuras", "Patineta", "Pelota de tenis", "Gorra",
        "Set de dibujo", "Bicicleta", "Sudadera", "Lámpara LED", "Power bank"
    ]
    descripciones = [
        "Audífonos inalámbricos con bluetooth.",
        "Balón oficial de baloncesto.",
        "Videojuego de acción para consola.",
        "Reloj digital resistente al agua.",
        "Mochila escolar con varios compartimentos.",
        "Camiseta con diseño moderno.",
        "Novela de aventuras juvenil.",
        "Patineta profesional.",
        "Set de pelotas de tenis.",
        "Gorra ajustable con logo.",
        "Kit profesional de dibujo.",
        "Bicicleta de montaña.",
        "Sudadera con capucha.",
        "Lámpara LED para escritorio.",
        "Batería portátil para celular."
    ]
elif grupo == "adolescente" and genero == "femenino":
    productos = [
        "Audífonos", "Bolso", "Videojuego", "Reloj deportivo", "Mochila",
        "Camiseta", "Libro de romance", "Patines", "Set de maquillaje", "Gorra",
        "Set de dibujo", "Bicicleta", "Sudadera", "Lámpara LED", "Power bank"
    ]
    descripciones = [
        "Audífonos inalámbricos con bluetooth.",
        "Bolso de moda juvenil.",
        "Videojuego de aventuras para consola.",
        "Reloj digital resistente al agua.",
        "Mochila escolar con varios compartimentos.",
        "Camiseta con diseño moderno.",
        "Novela romántica juvenil.",
        "Patines profesionales.",
        "Kit de maquillaje para adolescentes.",
        "Gorra ajustable con logo.",
        "Kit profesional de dibujo.",
        "Bicicleta de montaña.",
        "Sudadera con capucha.",
        "Lámpara LED para escritorio.",
        "Batería portátil para celular."
    ]
elif grupo == "adulto mayor" and genero == "masculino":
    productos = [
        "Bastón", "Reloj clásico", "Libro de historia", "Gorra", "Sudoku",
        "Radio portátil", "Bufanda", "Taza térmica", "Pantuflas", "Camiseta",
        "Set de jardinería", "Termómetro digital", "Libro de recetas", "Lámpara de lectura", "Manta"
    ]
    descripciones = [
        "Bastón ergonómico y ligero.",
        "Reloj de pulsera elegante.",
        "Libro sobre historia mundial.",
        "Gorra para proteger del sol.",
        "Libro de pasatiempos Sudoku.",
        "Radio AM/FM portátil.",
        "Bufanda de lana suave.",
        "Taza que mantiene el café caliente.",
        "Pantuflas cómodas.",
        "Camiseta de algodón.",
        "Herramientas para jardinería.",
        "Termómetro fácil de usar.",
        "Recetario para adultos mayores.",
        "Lámpara flexible para leer.",
        "Manta suave y abrigadora."
    ]
elif grupo == "adulto mayor" and genero == "femenino":
    productos = [
        "Bastón", "Reloj clásico", "Libro de cocina", "Sombrero", "Sudoku",
        "Radio portátil", "Bufanda", "Taza térmica", "Pantuflas", "Camiseta",
        "Set de jardinería", "Termómetro digital", "Libro de poesía", "Lámpara de lectura", "Manta"
    ]
    descripciones = [
        "Bastón ergonómico y ligero.",
        "Reloj de pulsera elegante.",
        "Libro de recetas saludables.",
        "Sombrero para proteger del sol.",
        "Libro de pasatiempos Sudoku.",
        "Radio AM/FM portátil.",
        "Bufanda de lana suave.",
        "Taza que mantiene el café caliente.",
        "Pantuflas cómodas.",
        "Camiseta de algodón.",
        "Herramientas para jardinería.",
        "Termómetro fácil de usar.",
        "Libro de poesía para adultos mayores.",
        "Lámpara flexible para leer.",
        "Manta suave y abrigadora."
    ]
else:
    productos = []
    descripciones = []

print("\nProductos disponibles:")
print("1. " + productos[0])
print("2. " + productos[1])
print("3. " + productos[2])
print("4. " + productos[3])
print("5. " + productos[4])
print("6. " + productos[5])
print("7. " + productos[6])
print("8. " + productos[7])
print("9. " + productos[8])
print("10. " + productos[9])
print("11. " + productos[10])
print("12. " + productos[11])
print("13. " + productos[12])
print("14. " + productos[13])
print("15. " + productos[14])

seleccion = input("\nSelecciona un producto (1-15): ")
if seleccion == "1":
    print("\nDescripción de '" + productos[0] + "': " + descripciones[0])
elif seleccion == "2":
    print("\nDescripción de '" + productos[1] + "': " + descripciones[1])
elif seleccion == "3":
    print("\nDescripción de '" + productos[2] + "': " + descripciones[2])
elif seleccion == "4":
    print("\nDescripción de '" + productos[3] + "': " + descripciones[3])
elif seleccion == "5":
    print("\nDescripción de '" + productos[4] + "': " + descripciones[4])
elif seleccion == "6":
    print("\nDescripción de '" + productos[5] + "': " + descripciones[5])
elif seleccion == "7":
    print("\nDescripción de '" + productos[6] + "': " + descripciones[6])
elif seleccion == "8":
    print("\nDescripción de '" + productos[7] + "': " + descripciones[7])
elif seleccion == "9":
    print("\nDescripción de '" + productos[8] + "': " + descripciones[8])
elif seleccion == "10":
    print("\nDescripción de '" + productos[9] + "': " + descripciones[9])
elif seleccion == "11":
    print("\nDescripción de '" + productos[10] + "': " + descripciones[10])
elif seleccion == "12":
    print("\nDescripción de '" + productos[11] + "': " + descripciones[11])
elif seleccion == "13":
    print("\nDescripción de '" + productos[12] + "': " + descripciones[12])
elif seleccion == "14":
    print("\nDescripción de '" + productos[13] + "': " + descripciones[13])
elif seleccion == "15":
    print("\nDescripción de '" + productos[14] + "': " + descripciones[14])
else:
    print("Selección no válida.")