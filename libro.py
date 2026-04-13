class Libro:
    def __init__(self, titulo, autor, isbn, paginas, edicion, editorial, ciudad, pais, fecha):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.paginas = paginas
        self.edicion = edicion
        self.editorial = editorial
        self.ciudad = ciudad
        self.pais = pais
        self.fecha = fecha

    def get_titulo(self):
        return self.titulo

    def get_autor(self):
        return self.autor

    def get_isbn(self):
        return self.isbn

    def get_paginas(self):
        return self.paginas

    def get_edicion(self):
        return self.edicion

    def get_editorial(self):
        return self.editorial

    def get_ciudad(self):
        return self.ciudad

    def get_pais(self):
        return self.pais

    def get_fecha(self):
        return self.fecha



    def set_titulo(self, titulo):
        self.titulo = titulo

    def set_autor(self, autor):
        self.autor = autor

    def set_isbn(self, isbn):
        self.isbn = isbn

    def set_paginas(self, paginas):
        self.paginas = paginas

    def set_edicion(self, edicion):
        self.edicion = edicion

    def set_editorial(self, editorial):
        self.editorial = editorial

    def set_ciudad(self, ciudad):
        self.ciudad = ciudad

    def set_pais(self, pais):
        self.pais = pais

    def set_fecha(self, fecha):
        self.fecha = fecha

    def leer(self):
        self.titulo = input("Ingrese titulo: ")
        self.isbn = input("Ingrese ISBN: ")
        self.paginas = int(input("Ingrese paginas: "))
        self.edicion = input("Ingrese edicion: ")
        self.editorial = input("Ingrese editorial: ")
        self.ciudad = input("Ingrese ciudad: ")
        self.pais = input("Ingrese pais: ")
        self.fecha = input("Ingrese fecha: ")

    def mostrar(self):
        print("Título:", self.titulo, self.edicion)
        print("Autor:", self.autor.get_nombre(), ",", self.autor.get_apellido())
        print("ISBN:", self.isbn)
        print(self.editorial + ",", self.ciudad, "(" + self.pais + ")")
        print(self.fecha)
        print(str(self.paginas) + " páginas")