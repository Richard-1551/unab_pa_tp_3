from punto import Punto

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def eje_x(self):
        return self.x

    def eje_y(self):
        return self.y

    def impresion(self):
        return "Punto(" + str(self.x) + ", " + str(self.y) + ")"

    def opuesto(self):
        return Punto(-self.x, -self.y)

    def mover(self, dx, dy):
        self.x = self.x + dx
        self.y = self.y + dy


class Linea:
    def __init__(self, punto_a, punto_b):
        self._punto_a = punto_a
        self._punto_b = punto_b

    def mueve_derecha(self, d):
        self._punto_a.x = self._punto_a.x + d
        self._punto_b.x = self._punto_b.x + d

    def mueve_izquierda(self, d):
        self._punto_a.x = self._punto_a.x - d
        self._punto_b.x = self._punto_b.x - d

    def mueve_arriba(self, d):
        self._punto_a.y = self._punto_a.y + d
        self._punto_b.y = self._punto_b.y + d

    def mueve_abajo(self, d):
        self._punto_a.y = self._punto_a.y - d
        self._punto_b.y = self._punto_b.y - d