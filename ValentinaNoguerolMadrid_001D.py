#lista d juegos (todos son de mis juegazos favoritos
juegos = {
    'G001': ['Hollow Knight', 'PC', 'accion', 'T', True, 'Team Cherry'],
    'G002': ['Celeste', 'Switch', 'puzzle', 'E', False, 'Extremely OK Games'],
    'G003': ['Hades', 'PS5', 'accion', 'T', False, 'Supergiant Games'],
    'G004': ['Stardew Valley', 'PC', 'simulacion', 'E', True, 'ConcernedApe'],
    'G005': ['Dead Cells', 'Switch', 'accion', 'T', False, 'Motion Twin'],
    'G006': ['Untitled Goose Game', 'Xbox', 'estrategia', 'E', True, 'House House']
}

inventario = {
    'G001': [14990, 7],
    'G002': [19990, 0],  #inicia sin stock para probar filtros de la Opción 2
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}


#funciones deñ sistema

def leer_opcion():

    while True:
        try:
            opcion_str = input("Ingrese opción: ")
            opcion = int(opcion_str)
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")


def stock_plataforma(plataforma, dict_juegos, dict_inventario):

    #suma y muestra stock sin distinguir MAYUS y minus
    total_stock = 0
    plataforma_buscar = plataforma.strip().lower()
    
    for codigo, datos in dict_juegos.items():
        plat_juego = datos[1].strip().lower()
        if plat_juego == plataforma_buscar:
            if codigo in dict_inventario:
                total_stock += dict_inventario[codigo][1]
                
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max, dict_juegos, dict_inventario):

    #busca juegos dentro de un rango de precio y los ordena alfabeticamente
    resultados = []
    for codigo, datos_inv in dict_inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        if p_min <= precio <= p_max and stock > 0:
            if codigo in dict_juegos:
                titulo = dict_juegos[codigo][0]
                resultados.append((titulo, codigo))
                
    if not resultados:
        print("No hay juegos en ese rango de precios.")
    else:

        resultados.sort(key=lambda x: x[0].lower())
        lista_formateada = [f"'{t}--{c}'" for t, c in resultados]
        print(f"Los juegos encontrados son: [{', '.join(lista_formateada)}]")


def buscar_codigo(codigo, dict_juegos):

    #verifiva q exista el codigo

    cod_buscar = codigo.strip().upper()
    for k in dict_juegos.keys():
        if k.upper() == cod_buscar:
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, dict_juegos, dict_inventario):

    #busca el codigo y lo actualiza
    cod_buscar = codigo.strip().upper()
    clave_exacta = None
    for k in dict_juegos.keys():
        if k.upper() == cod_buscar:
            clave_exacta = k
            break
            
    if clave_exacta and clave_exacta in dict_inventario:
        dict_inventario[clave_exacta][0] = nuevo_precio
        return True
    return False


#validaciones opc 4

def validar_no_vacio(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor != "":
            return valor
        print("No debe contener solo espacios en blanco ni estar vacío")


def agregar_juego(dict_juegos, dict_inventario):
    while True:
        codigo = input("Ingrese código del juego: ").strip()
        if codigo == "":
            print("El código no puede estar vacío.")
            continue
        if buscar_codigo(codigo, dict_juegos):
            print("El código ya existe. Ingrese uno nuevo.")
            continue
        break
        
    titulo = validar_no_vacio("Ingrese título: ")
    plataforma = validar_no_vacio("Ingrese plataforma: ")
    genero = validar_no_vacio("Ingrese género: ")
    
    while True:
        clasificacion = input("Ingrese clasificación: ").strip().upper()
        if clasificacion in ['E', 'T', 'M']:
            break
        print("Debe ser exactamente 'E', 'T' o 'M'")
        
    while True:
        multi = input("¿Es multiplayer? (s/n): ").strip().lower()
        if multi in ['s', 'n']:
            es_multiplayer = True if multi == 's' else False
            break
        print("Debe ingresar 's' o 'n'")
        
    editor = validar_no_vacio("Ingrese editor: ")
    
    while True:
        try:
            precio = int(input("Ingrese precio: "))
            if precio > 0:
                break
            print("Número entero mayor que cero")
        except ValueError:
            print("Debe ingresar un número entero válido")
            
    while True:
        try:
            stock = int(input("Ingrese stock: "))
            if stock >= 0:
                break
            print("Número entero mayor o igual a cero")
        except ValueError:
            print("Debe ingresar un número entero válido")
            
    #guardado de datos
    codigo_clave = codigo.upper()
    dict_juegos[codigo_clave] = [titulo, plataforma, genero, clasificacion, es_multiplayer, editor]
    dict_inventario[codigo_clave] = [precio, stock]
    print("Juego agregado")


def eliminar_juego(dict_juegos, dict_inventario):
    """Opción 5: Elimina un videojuego de ambos diccionarios de datos."""
    codigo = input("Ingrese código del juego a eliminar: ").strip().upper()
    
    clave_exacta = None
    for k in dict_juegos.keys():
        if k.upper() == codigo:
            clave_exacta = k
            break
            
    if clave_exacta:
        del dict_juegos[clave_exacta]
        if clave_exacta in dict_inventario:
            del dict_inventario[clave_exacta]
        print("Juego eliminado exitosamente")
    else:
        print("El código no existe")


def mostrar_menu():
    print("\n--------- MENÚ PRINCIPAL ---------")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("------------------------------------")


#ciclo programa principal

def main():
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            plat = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plat, juegos, inventario)
            
        elif opcion == 2:
            while True:
                try:
                    p_min_str = input("Ingrese precio mínimo: ")
                    p_min = int(p_min_str)
                    p_max_str = input("Ingrese precio máximo: ")
                    p_max = int(p_max_str)
                    
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("Los valores deben ser mayores o iguales a cero y el p_min menor o igual al p_max")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
            busqueda_precio(p_min, p_max, juegos, inventario)
            
        elif opcion == 3:
            while True:
                cod = input("Ingrese código del juego: ")
                
                while True:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            break
                        print("El precio debe ser un entero positivo")
                    except ValueError:
                        print("Debe ingresar un número entero válido")
                        
                exito = actualizar_precio(cod, nuevo_precio, juegos, inventario)
                if exito:
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp != 's':
                    break
                    
        elif opcion == 4:
            agregar_juego(juegos, inventario)
            
        elif opcion == 5:
            eliminar_juego(juegos, inventario)
            
        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == '__main__':
    main()

