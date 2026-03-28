import requests
from bs4 import BeautifulSoup

# Hacer solicitud
response = requests.get('https://books.toscrape.com/')


soup = BeautifulSoup(response.text, "html.parser")


print("Opciones de busqeuda de libros :")
print("1-Accion")
print("2-Misterio")
print("3-Ficcion")
opcion = input("Ingrese el número de la categoría que desea buscar: ")
if opcion == '1':
    print("Has seleccionado la categoría de Viaje.")



    response_viaje = requests.get("https://books.toscrape.com/catalogue/category/books/travel_2/index.html")
    soup_viaje = BeautifulSoup(response_viaje.text, "html.parser")
    libros_viaje = soup_viaje.find_all('article' , class_="product_pod")
    print("Libros de la categoría Viaje:")



    for libro in libros_viaje[:5]: 
        titulo=libro.find("h3").find("a")["title"]       #si es solo el libro con usar h3 solo y cambiar soup
        precio=libro.find("p",class_="price_color").text #class esta reservada ,va con _

        print(f"Titulo: {titulo}, Precio: {precio}")



elif opcion == '2':
    print("Has seleccionado la categoría de Misterio.")
    response_misterio = requests.get("https://books.toscrape.com/catalogue/category/books/mystery_3/index.html")
    soup_misterio = BeautifulSoup(response_misterio.text, "html.parser")
    libros_misterio = soup_misterio.find_all('article' , class_="product_pod")
    print("Libros de la categoría Misterio:")



    for libro in libros_misterio[:5]: 
        titulo=libro.find("h3").find("a")["title"]       #si es solo el libro con usar h3 solo y cambiar soup
        precio=libro.find("p",class_="price_color").text #class esta reservada ,va con _

        print(f"Titulo: {titulo}, Precio: {precio}")



elif opcion == '3':
    print("Has seleccionado la categoría de Ficcion.")

    response_ficcion = requests.get("https://books.toscrape.com/catalogue/category/books/fiction_10/index.html")
    soup_ficcion = BeautifulSoup(response_ficcion.text, "html.parser")
    libros_ficcion = soup_ficcion.find_all('article' , class_="product_pod")
    print("Libros de la categoría Ficcion:")



    for libro in libros_ficcion[:5]: 
        titulo=libro.find("h3").find("a")["title"]       #si es solo el libro con usar h3 solo y cambiar soup
        precio=libro.find("p",class_="price_color").text #class esta reservada ,va con _

        print(f"Titulo: {titulo}, Precio: {precio}")






