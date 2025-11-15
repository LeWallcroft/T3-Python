class LaberintoEnergia:
    def __init__(self):  # También corregí _init_ por __init__
        self.laberinto = [
            [1, 1, 1, 1, 99, 1, 1, 1, "I"],
            [1, 99, 99, 1, 99, 1, 99, 1, 99],
            [1, 1, 99, 1, 1, 1, 99, 1, 99],
            [99, 1, 99, 1, 99, 99, 99, 1, 99],
            [1, 1, 99, -1, 1, 1, 1, 3, 99],
            [-2, 99, 99, 1, 99, 99, 99, 1, 1],
            [1, 99, 1, -1, 1, 1, 1, 1, 99],
            [1, 99, 99, 99, 99, 2, 99, 1, 99],
            ["F", 1, 3, 1, 1, 1, 99, 1, 1]
        ]
        
        self.inicio = (0, 8)
        self.fin = (8, 0)
        self.energia_inicial = 18
        self.direcciones = [(0, -1), (1, 0), (-1, 0), (0, 1)]
        
    def obtener_valor_celda(self, x, y):
        valor = self.laberinto[x][y]
        if valor == "I" or valor == "F":
            return 0
        return valor
    
    def es_valido(self, x, y, visitado, energia_actual):
        if x < 0 or x >= 9 or y < 0 or y >= 9:
            return False
        
        if visitado[x][y]:
            return False
        
        if self.laberinto[x][y] == 99:
            return False
        
        valor = self.obtener_valor_celda(x, y)
        
        if valor > 0 and energia_actual - valor < 0:
            return False
        
        return True
    
    def backtracking(self, x, y, visitado, camino_actual, energia_actual, caminos_encontrados):
        if (x, y) == self.fin:
            caminos_encontrados.append((camino_actual[:], energia_actual))
            return True
        
        visitado[x][y] = True
        
        encontrado = False
        for dx, dy in self.direcciones:
            nuevo_x, nuevo_y = x + dx, y + dy
            
            if self.es_valido(nuevo_x, nuevo_y, visitado, energia_actual):
                valor_celda = self.obtener_valor_celda(nuevo_x, nuevo_y)
                nueva_energia = energia_actual
                
                if valor_celda > 0:
                    nueva_energia -= valor_celda
                elif valor_celda < 0:
                    nueva_energia += abs(valor_celda)
                
                camino_actual.append((nuevo_x, nuevo_y))
                
                if self.backtracking(nuevo_x, nuevo_y, visitado, camino_actual, nueva_energia, caminos_encontrados):
                    encontrado = True
                
                camino_actual.pop()
        
        visitado[x][y] = False
        return encontrado
    
    def resolver(self):
        print("=== LABERINTO ORIGINAL ===")
        print("I (VERDE) = INICIO - F (ROJO) = FINAL")
        self.mostrar_laberinto()
        
        visitado = [[False for _ in range(9)] for _ in range(9)]
        caminos_encontrados = []
        
        camino_actual = [self.inicio]
        visitado[self.inicio[0]][self.inicio[1]] = True
        
        encontrado = self.backtracking(
            self.inicio[0], self.inicio[1], 
            visitado, camino_actual, 
            self.energia_inicial, caminos_encontrados
        )
        
        print("\n=== RESULTADOS ===")
        print(f"Punto de partida: I (VERDE) en posición {self.inicio}")
        print(f"Punto de llegada: F (ROJO) en posición {self.fin}")
        print(f"Energía inicial: {self.energia_inicial}")
        
        if caminos_encontrados:
            mejor_camino = caminos_encontrados[0]
            mejor_energia = caminos_encontrados[0][1]
            for camino in caminos_encontrados:
                if camino[1] > mejor_energia:
                    mejor_camino = camino
                    mejor_energia = camino[1]
            
            print("¡SE ENCONTRÓ UN CAMINO VÁLIDO!")
            print(f"Energía restante: {mejor_energia}")
            print(f"Longitud del camino: {len(mejor_camino[0])} casillas")
            print("\nMejor camino encontrado:")
            
            self.mostrar_camino(mejor_camino[0])
            
            print("\nCoordenadas del camino:")
            for i, (x, y) in enumerate(mejor_camino[0]):
                valor = self.obtener_valor_celda(x, y)
                tipo = "INICIO" if (x,y) == self.inicio else "FINAL" if (x,y) == self.fin else "NORMAL"
                print(f"Paso {i+1}: ({x},{y}) - Valor: {valor} - Tipo: {tipo}")
                
            print("\nConsumo de energía paso a paso:")
            energia = self.energia_inicial
            print(f"Paso 0: Energía inicial = {energia}")
            for i, (x, y) in enumerate(mejor_camino[0][1:], 1):
                valor = self.obtener_valor_celda(x, y)
                if valor > 0:
                    energia -= valor
                    print(f"Paso {i}: Celda ({x},{y}) gasta {valor} → Energía = {energia}")
                elif valor < 0:
                    energia += abs(valor)
                    print(f"Paso {i}: Celda ({x},{y}) recupera {abs(valor)} → Energía = {energia}")
                else:
                    print(f"Paso {i}: Celda ({x},{y}) sin cambio → Energía = {energia}")
                    
        else:
            print("NO SE ENCONTRÓ NINGÚN CAMINO VÁLIDO")
            print("No existe un camino que permita llegar al destino con la energía disponible")
    
    def mostrar_laberinto(self):
        for i, fila in enumerate(self.laberinto):
            linea = ""
            for j, valor in enumerate(fila):
                if (i, j) == self.inicio:
                    linea += " I "
                elif (i, j) == self.fin:
                    linea += " F "
                elif valor == 99:
                    linea += " █ "
                elif valor == 0:
                    linea += " 0 "
                elif valor > 0:
                    linea += f" {valor} "
                else:
                    linea += f"{valor} "
            print(linea)
    
    def mostrar_camino(self, camino):
        laberinto_camino = []
        for fila in self.laberinto:
            laberinto_camino.append(fila[:])
        
        for x, y in camino:
            if (x, y) != self.inicio and (x, y) != self.fin:
                laberinto_camino[x][y] = 'X'
        
        print("Laberinto con el camino marcado (X):")
        for i, fila in enumerate(laberinto_camino):
            linea = ""
            for j, valor in enumerate(fila):
                if (i, j) == self.inicio:
                    linea += " I "
                elif (i, j) == self.fin:
                    linea += " F "
                elif valor == 'X':
                    linea += " X "
                elif valor == 99:
                    linea += " █ "
                elif valor == 0:
                    linea += " 0 "
                elif valor > 0:
                    linea += f" {valor} "
                else:
                    linea += f"{valor} "
            print(linea)

if __name__ == "__main__":  # CORREGIDO: __name__ en lugar de _name_
    solucion = LaberintoEnergia()
    solucion.resolver()