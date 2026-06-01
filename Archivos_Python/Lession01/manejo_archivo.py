from logging import exception

try:
    archivo = open('prueba.txt', 'w', encoding='utf8')
    archivo.write('agregamos informacion al archivo')
    archivo.write('adios')
except Exception as e:
    print(e)
finally:
    archivo.close()
