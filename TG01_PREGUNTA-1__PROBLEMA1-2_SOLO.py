import numpy as np
import math
import matplotlib.pyplot as plt
from matplotlib import cm

def graficar_9_modos_3d(Lx, Ly, Lz, c=343.0):

    modos = []
    limite_n = 6 
    
    for nx in range(limite_n):
        for ny in range(limite_n):
            for nz in range(limite_n):
                if nx == 0 and ny == 0 and nz == 0:
                    continue
                frecuencia = (c / 2) * math.sqrt((nx / Lx)**2 + (ny / Ly)**2 + (nz / Lz)**2)
                modos.append({'indices': (nx, ny, nz), 'frecuencia': frecuencia})
                
    # Ordenamos de menor a mayor y nos quedamos estrictamente con los primeros 9
    primeros_9 = sorted(modos, key=lambda x: x['frecuencia'])[:9]

    # ============
    # GRÁFICOS 3D 
    # ============
    print(f"\nGenerando gráficos 3D de las superficies para sala de {Lx}x{Ly}x{Lz} m...")
    fig = plt.figure(figsize=(16, 12))
    fig.suptitle('Distribución SPL en Superficies del Recinto (Primeros 9 modos)', fontsize=16)

    # Definir la escala de colores y normalizar de 30 a 90
    cmap = cm.jet 
    norm = plt.Normalize(vmin=30, vmax=90)
    
    res = 30 # Resolución de la cuadrícula de las paredes (mayor = mejor calidad)
    
    x = np.linspace(0, Lx, res)
    y = np.linspace(0, Ly, res)
    z = np.linspace(0, Lz, res)
    
    # Crear mallas 2D para cada orientación de pared
    X_xy, Y_xy = np.meshgrid(x, y) # Para suelo y techo
    X_xz, Z_xz = np.meshgrid(x, z) # Para paredes frontales/traseras
    Y_yz, Z_yz = np.meshgrid(y, z) # Para paredes laterales

    for i in range(9):
        ax = fig.add_subplot(3, 3, i+1, projection='3d')
        nx, ny, nz = primeros_9[i]['indices']
        f_val = primeros_9[i]['frecuencia']
        
        # Función para calcular Nivel de Presión Sonora (SPL) escalado
        def calc_spl(X_grid, Y_grid, Z_grid):
            # 1. Presión normalizada P en el rango [-1, 1]
            P = np.cos(nx * np.pi * X_grid / Lx) * np.cos(ny * np.pi * Y_grid / Ly) * np.cos(nz * np.pi * Z_grid / Lz)
            
            # 2. Convertir a decibeles. Asumimos el antinodo máximo (P=1) como 90 dB
            P_abs = np.abs(P)
            P_abs[P_abs < 1e-5] = 1e-5 # Evitar logaritmo de cero en los nodos
            Lp = 90 + 20 * np.log10(P_abs)

            ## print(f"Modos: ({nx},{ny},{nz}), SPL mínimo = {Lp.min():.1f} dB, SPL máximo = {Lp.max():.1f} dB") # Esto es para verificar que los valores de SPL en caso de dudas.

            # 3. Limitar (clip) el piso de ruido a 30 dB
            return np.clip(Lp, 30, 90)

        # 1. Pintar Suelo (Z = 0) y Techo (Z = Lz)  
        Lp_suelo = calc_spl(X_xy, Y_xy, np.zeros_like(X_xy))
        Lp_techo = calc_spl(X_xy, Y_xy, np.full_like(X_xy, Lz))
        ax.plot_surface(X_xy, Y_xy, np.zeros_like(X_xy), facecolors=cmap(norm(Lp_suelo)), rstride=1, cstride=1, shade=False)
        ax.plot_surface(X_xy, Y_xy, np.full_like(X_xy, Lz), facecolors=cmap(norm(Lp_techo)), rstride=1, cstride=1, shade=False)

        # 2. Pintar Pared Frontal (Y = 0) y Trasera (Y = Ly)
        Lp_front = calc_spl(X_xz, np.zeros_like(X_xz), Z_xz)
        Lp_back  = calc_spl(X_xz, np.full_like(X_xz, Ly), Z_xz)
        ax.plot_surface(X_xz, np.zeros_like(X_xz), Z_xz, facecolors=cmap(norm(Lp_front)), rstride=1, cstride=1, shade=False)
        ax.plot_surface(X_xz, np.full_like(X_xz, Ly), Z_xz, facecolors=cmap(norm(Lp_back)), rstride=1, cstride=1, shade=False)

        # 3. Pintar Pared Izquierda (X = 0) y Derecha (X = Lx)
        Lp_left  = calc_spl(np.zeros_like(Y_yz), Y_yz, Z_yz)
        Lp_right = calc_spl(np.full_like(Y_yz, Lx), Y_yz, Z_yz)
        ax.plot_surface(np.zeros_like(Y_yz), Y_yz, Z_yz, facecolors=cmap(norm(Lp_left)), rstride=1, cstride=1, shade=False)
        ax.plot_surface(np.full_like(Y_yz, Lx), Y_yz, Z_yz, facecolors=cmap(norm(Lp_right)), rstride=1, cstride=1, shade=False)

        ax.set_title(f"Modo ({nx},{ny},{nz}) - {f_val:.1f} Hz")
        ax.set_xlabel('X (m)')
        ax.set_ylabel('Y (m)')
        ax.set_zlabel('Z (m)')
        ax.set_xlim([0, Lx])
        ax.set_ylim([0, Ly])
        ax.set_zlim([0, Lz])
        
        # Mantener proporciones geométricas reales de la sala
        try:
            ax.set_box_aspect((Lx, Ly, Lz)) 
        except:
            pass

    # Agregar la barra de color global exacta (30 a 90 en saltos de 10)
    sm = cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar_ax = fig.add_axes([0.92, 0.15, 0.02, 0.7])
    cbar = fig.colorbar(sm, cax=cbar_ax, ticks=[30, 40, 50, 60, 70, 80, 90])
    cbar.set_label('Nivel de Presión Sonora (dB)')
    
    plt.subplots_adjust(left=0.05, right=0.9, top=0.92, bottom=0.05, wspace=0.1, hspace=0.2)
    plt.show()

# =================
# Ingreso de datos  
# =================

print("--- GRAFICADOR 3D DE MODOS NORMALES ---")
largo = float(input("Ingrese el largo de la sala (Lx) en metros: "))
ancho = float(input("Ingrese el ancho de la sala (Ly) en metros: "))
alto = float(input("Ingrese el alto de la sala (Lz) en metros: "))

graficar_9_modos_3d(largo, ancho, alto)