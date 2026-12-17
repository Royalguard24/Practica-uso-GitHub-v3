# ==============================================================================
# FPY1101 - PLANTILLA BASE (60% RESUELTO): SISTEMA DE INVENTARIO "FERREFÁCIL"
# Instrucciones: Completa las secciones marcadas con # TODO (40% restante)
# respetando las reglas del enunciado y sin utilizar variables globales.
# ==============================================================================

# ---------- 1. FUNCIONES DE VALIDACIÓN (RESUELTAS) ----------
# Validan que los datos cumplan las reglas de negocio (retornan True o False, sin print).

def validar_texto_no_vacio(texto):
    """Valida que un texto no esté vacío ni contenga solo espacios en blanco."""
    return len(texto.strip()) > 0

def validar_precio(precio_str):
    """Valida que el precio ingresado sea un número entero mayor que cero."""
    try:
        return int(precio_str) > 0
    except ValueError:
        return False

def validar_stock(stock_str):
    """Valida que el stock ingresado sea un número entero mayor o igual a cero."""
    try:
        return int(stock_str) >= 0
    except ValueError:
        return False


# ---------- 2. FUNCIONES AUXILIARES Y OPERACIONES (BASE + TODO) ----------

def buscar_producto(codigo, diccionario):
    """Recorre el diccionario y retorna True si el código existe (sin distinguir mayúsculas)."""
    codigo_norm = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_norm:
            return True
    return False

def obtener_clave_real(codigo, diccionario):
    """Retorna la clave exacta almacenada en el diccionario o None si no existe."""
    codigo_norm = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigo_norm:
            return clave
    return None

def stock_por_categoria(categoria, productos, inventario):
    """Calcula y muestra la suma del stock total para una categoría específica."""
    # TODO (1/4): Implementar acumulación por categoría.
    # 1. Normalizar 'categoria' con .strip().lower()
    # 2. Recorrer el diccionario 'productos'.
    # 3. Si la categoría del producto coincide (sin distinguir mayúsculas), sumar inventario[codigo][1]
    # 4. Mostrar en pantalla: f"El total de stock disponible es: {total}"
    categoria.strip().lower() 
    total = 0
    for codigo, datos in productos.items():
        if datos[1].strip().lower() == categoria:
            total += inventario[codigo][1]
    print(f'El total de stock disponible es: {total}')
    
    

def busqueda_precio_rango(min_p, max_p, productos, inventario):
    """Muestra ordenados alfabéticamente los productos (Nombre--Código) en rango con stock > 0."""
    # TODO (2/4): Implementar filtrado por rango de precio y stock disponible.
    # 1. Recorrer 'inventario' y verificar: min_p <= precio <= max_p y stock > 0
    # 2. Agregar cada coincidencia a una lista con formato f"{productos[codigo][0]}--{codigo}"
    # 3. Si la lista tiene elementos, ordenarla con .sort() e imprimir los resultados
    # 4. Si está vacía, imprimir: "No hay productos en ese rango de precios."
    encontradas = []
    for codigo, datos in inventario.items():
        if min_p <= datos[0] <= max_p and datos[1] > 0:
            encontradas.append(f"{productos[codigo][0]}--{codigo}")
            encontradas.sort()
    if encontradas:
        print(f'Productos encontrados: {encontradas}')
    elif not encontradas:
        print('No hay productos en ese rango de precios.')
    


def actualizar_stock(codigo, nuevo_stock, inventario):
    """Actualiza el stock de un producto si el código existe en inventario."""
    if buscar_producto(codigo, inventario):
        # TODO (3/4): Obtener la clave real con obtener_clave_real() y actualizar
        # el stock (índice 1) en el diccionario 'inventario' con 'nuevo_stock'.
        clave_real = obtener_clave_real(codigo, inventario)
        inventario[clave_real][1] = nuevo_stock
        return True
    return False

def agregar_producto(codigo, nombre, categoria, precio, stock, productos, inventario):
    """Agrega un nuevo producto a ambos diccionarios si el código no existe."""
    if buscar_producto(codigo, productos):
        return False
    codigo_limpio = codigo.strip().upper()
    productos[codigo_limpio] = [nombre.strip(), categoria.strip()]
    inventario[codigo_limpio] = [precio, stock]
    return True

def eliminar_producto(codigo, productos, inventario):
    """Elimina un producto de ambos diccionarios si el código existe."""
    if buscar_producto(codigo, productos):
        clave_real = obtener_clave_real(codigo, productos)
        del productos[clave_real]
        del inventario[clave_real]
        return True
    return False


# ---------- 3. INTERFAZ Y ORQUESTACIÓN PRINCIPAL (BASE + TODO) ----------

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por categoría")
    print("2. Búsqueda por rango de precio")
    print("3. Actualizar stock")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("====================================")

def leer_opcion():
    """Solicita y valida que la opción ingresada sea un entero entre 1 y 6."""
    while True:
        try:
            op = int(input("Ingrese opción: "))
            if 1 <= op <= 6:
                return op
            print("Debe seleccionar una opción válida.")
        except ValueError:
            print("Debe seleccionar una opción válida.")

def main():
    # Diccionarios iniciales creados en el programa principal (cero variables globales)
    productos = {
        "A001": ["Martillo", "Herramientas"],
        "A002": ["Clavos", "Fijaciones"],
        "A003": ["Taladro", "Herramientas"],
        "A004": ["Nivel Burbuja", "Medicion"]
    }
    inventario = {
        "A001": [5000, 10],
        "A002": [1000, 100],
        "A003": [45000, 5],
        "A004": [8990, 0]
    }

    opcion = 0
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            cat = input("Ingrese categoría a consultar: ")
            stock_por_categoria(cat, productos, inventario)

        elif opcion == 2:
            # Validación de enteros y rango en el programa principal
            while True:
                try:
                    min_p = int(input("Ingrese precio mínimo: "))
                    max_p = int(input("Ingrese precio máximo: "))
                    if min_p < 0 or max_p < 0 or min_p > max_p:
                        print("Error: Los precios deben ser >= 0 y el mínimo <= máximo.")
                    else:
                        break
                except ValueError:
                    print("Debe ingresar valores enteros.")
            busqueda_precio_rango(min_p, max_p, productos, inventario)

        elif opcion == 3:
            cod = input("Ingrese código del producto: ")
            while True:
                stock_in = input("Ingrese nuevo stock: ")
                if validar_stock(stock_in):
                    nuevo_stock = int(stock_in)
                    break
                print("Error: El stock debe ser un número entero mayor o igual a cero.")

            if actualizar_stock(cod, nuevo_stock, inventario):
                print("Stock actualizado")
            else:
                print("El código no existe")

        elif opcion == 4:
            # TODO (4/4): Completar el flujo de registro de producto:
            # 1. Solicitar por teclado: código, nombre, categoría, precio y stock.
            # 2. Validar cada campo usando validar_texto_no_vacio(), validar_precio() y validar_stock().
            #    Verificar también que el código no exista previamente.
            # 3. Si algún dato falla, mostrar mensaje de error y no registrar.
            # 4. Si todos son válidos, convertir precio y stock a int, llamar a agregar_producto()
            #    e imprimir "Producto agregado" o "El código ya existe".
            codigo = input('Ingrese codigo del producto: ')
            nombre = input('Ingrese el nombre del producto: ')
            categoria = input('Ingrese la categoria del producto: ')
            precio = input('Ingrese el precio de productos: ')
            stock = input('Ingrese el stock del producto: ')
            if not validar_texto_no_vacio(codigo) or not validar_texto_no_vacio(nombre) or not validar_texto_no_vacio(categoria):
                print('Error: Los campos de texto no pueden estar vacíos.')
            elif not validar_precio(precio):
                print('Error: El precio debe ser un número entero mayor que cero.')
            elif not validar_stock(stock):
                print('Error: El stock debe ser un número entero mayor o igual a cero.')
            else:
                precio_float = float(precio)
                stock_int = int(stock)
                if agregar_producto(codigo, nombre, categoria, precio_float, stock_int, productos, inventario):
                    print('Producto agregado')
                else:
                    print('El código ya existe')
            

        elif opcion == 5:
            cod = input("Ingrese código del producto a eliminar: ")
            if eliminar_producto(cod, productos, inventario):
                print("Producto eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")

if __name__ == "__main__":
    main()
