from dominio.pelicula import Pelicula
import os


class CatalogoPeliculas:

    @classmethod
    def agregar_peliculas(self,nombre):
        archivo = open("catalogo.txt", "a", encoding="utf8")
        pelicula = Pelicula(nombre)
        archivo.write(pelicula.nombre + "\n")
        print(pelicula)

    @staticmethod
    def lista_peliculas():
        try:
            with open("catalogo.txt","r", encoding="utf8") as archivo:
                mordisco_perro = archivo.read()
                print(mordisco_perro)
        except Exception as e:
            print(f"error pautado {e}")
    @staticmethod
    def eliminar():

        os.remove("catalogo.txt")
