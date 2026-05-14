import numpy as np
import math
import matplotlib.pyplot as plt
from matplotlib import cm

def calcular_primeros_20_modos(Lx, Ly, Lz, c=343.0):
    modos = []
    
    # Generamos combinaciones para nx, ny, nz probando números del 0 al 6. 
    # (El número 6 suficientemente grande para asegurar 
    # que encontraremos al menos 20 modos).
    limite_n = 6 
    
    for nx in range(limite_n):
        for ny in range(limite_n):
            for nz in range(limite_n):
                
                ## print(nx, ny, nz)  # Esto es para verificar que el programa está iterando correctamente en caso de dudas.
                # Evitamos el caso trivial donde todos los índices son cero, ya que no corresponde a un modo de resonancia.
                if nx == 0 and ny == 0 and nz == 0:
                    continue
                
                # Ecuación de Rayleigh
                termino_x = (nx / Lx)**2
                termino_y = (ny / Ly)**2
                termino_z = (nz / Lz)**2
                frecuencia = (c / 2) * math.sqrt(termino_x + termino_y + termino_z)
                
                # Clasificar el tipo de modo contando cuántos ceros hay
                ceros = [nx, ny, nz].count(0)
                if ceros == 2:
                    tipo = "Axial      "
                elif ceros == 1:
                    tipo = "Tangencial "
                else:
                    tipo = "Oblicuo    "
                    
                # Guardamos la información en una lista
                modos.append({
                    'indices': (nx, ny, nz),
                    'frecuencia': frecuencia,
                    'tipo': tipo
                })
    
    # ORDENAR LA LISTA: Ordenamos de menor a mayor frecuencia.
    modos_ordenados = sorted(modos, key=lambda x: x['frecuencia'])
    
    # Mostrar solo los primeros 20 resultados
    print(f"--- PRIMERAS 20 FRECUENCIAS DE RESONANCIA ---")
    print(f"Sala: {Lx}m x {Ly}m x {Lz}m | c = {c} m/s\n")
    print("Nº  | Modo (nx,ny,nz) | Frecuencia (Hz) | Tipo")
    print("-" * 55)
    
    for i, modo in enumerate(modos_ordenados[:20]):
        nx, ny, nz = modo['indices']
        freq = modo['frecuencia']
        tipo = modo['tipo']
        print(f"{i+1:02d}  |   ({nx},{ny},{nz})       |    {freq:6.2f} Hz   | {tipo}")
    
    ## IDENTIFICAR MODOS DEGENERADOS ##
    print("\n--- MODOS DEGENERADOS ---")
    degenerados = {}
    
    # Buscamos coincidencias dentro de los primeros 20 modos calculados (redondeando a 2 decimales)
    for modo in modos_ordenados[:20]:
        freq_redondeada = round(modo['frecuencia'], 2)
        
        # Si la frecuencia no existe en el diccionario, creamos una lista vacía para ella
        if freq_redondeada not in degenerados:
            degenerados[freq_redondeada] = []
            
        # Añadimos el modo a la lista correspondiente a esa frecuencia
        degenerados[freq_redondeada].append(modo)
        
    hay_degenerados = False
    
    # Revisamos para imprimir solo los que tienen más de un modo
    for freq, lista_modos in degenerados.items():
        if len(lista_modos) > 1:
            hay_degenerados = True
            print(f"\nFrecuencia: {freq:.2f} Hz compartida por {len(lista_modos)} modos:")
            for m in lista_modos:
                nx, ny, nz = m['indices']
                print(f"   -> Modo ({nx},{ny},{nz}) - {m['tipo']}")
                
    if not hay_degenerados:
        print("\nNo se encontraron modos degenerados entre las primeras 20 frecuencias.")

largo = float(input("Introduce el valor Lx: "))  # Lx
ancho = float(input("Introduce el valor Ly: "))  # Ly
alto = float(input("Introduce el valor Lz: "))  # Lz

calcular_primeros_20_modos(largo, ancho, alto)