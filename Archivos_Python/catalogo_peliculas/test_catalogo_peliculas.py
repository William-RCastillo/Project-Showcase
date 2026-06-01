from servicio.catalogo_peliculas import CatalogoPeliculas

condicion = False
while not condicion:
    listado = int(input(f"""1. agregar
2. Listar peliculas
3. Eliminar
4. Salir
Seleccione su opcion: """))

    if listado == 1:
        lista = input("pelicula a registrar: ")
        CatalogoPeliculas.agregar_peliculas(lista)
    elif listado == 2:
        CatalogoPeliculas.lista_peliculas()
    elif listado == 3:
        CatalogoPeliculas.eliminar()
    elif listado == 4:
        condicion = True
    else:
        print("elija un numero correcto")