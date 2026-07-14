[EFT_IgnacioGamonal.py](https://github.com/user-attachments/files/29989001/EFT_IgnacioGamonal.py)
# 1. DATOS INICIALES (Creados en el programa principal)
prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
}

bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2]
}

# 2. DEFINICIÓN DE FUNCIONES

# --- FUNCIÓN LECTURA MENÚ ---
def leer_opcion():
    """Solicita y valida que la opción sea un entero entre 1 y 6."""
    try:
        opcion = int(input("Ingrese opción: "))
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida")
            return None
    except ValueError:
        print("Debe seleccionar una opción válida")
        return None


# --- OPCIÓN 1: UNIDADES POR CATEGORÍA ---
def unidades_categoria(categoria, dicc_prendas, dicc_bodega):
    """Suma las unidades de bodega para todas las prendas de una categoría."""
    total_unidades = 0
    cat_buscada = categoria.strip().lower()
    
    for codigo, datos in dicc_prendas.items():
        cat_prenda = datos[1].strip().lower()
        if cat_prenda == cat_buscada:
            # Buscar en bodega por el mismo código
            if codigo in dicc_bodega:
                total_unidades += dicc_bodega[codigo][1]
                
    print(f"El total de unidades disponibles es: {total_unidades}")


# --- OPCIÓN 2: BÚSQUEDA POR RANGO DE PRECIO ---
def busqueda_precio(p_min, p_max, dicc_prendas, dicc_bodega):
    """Busca prendas con stock dentro de un rango de precios y las muestra ordenadas."""
    resultados = []
    
    for codigo, datos_bodega in dicc_bodega.items():
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in dicc_prendas:
                nombre_prenda = dicc_prendas[codigo][0]
                resultados.append(f"{nombre_prenda}--{codigo}")
                
    if len(resultados) > 0:
        # Ordenar alfabéticamente por el formato "Nombre--Código"
        resultados.sort()
        print(f"Las prendas encontradas son: {resultados}")
    else:
        print("No hay prendas en ese rango de precios.")


# --- COMPARTIDA (OPCIÓN 3 Y 5): BUSCAR CÓDIGO ---
def buscar_codigo(codigo, dicc_prendas):
    """Verifica si el código de prenda existe (insensible a mayúsculas/minúsculas)."""
    return codigo.upper() in dicc_prendas


# --- OPCIÓN 3: ACTUALIZAR PRECIO ---
def actualizar_precio(codigo, nuevo_precio, dicc_prendas, dicc_bodega):
    """Actualiza el precio en bodega de una prenda si existe."""
    codigo_up = codigo.upper()
    if buscar_codigo(codigo_up, dicc_prendas):
        dicc_bodega[codigo_up][0] = nuevo_precio
        return True
    return False


# --- OPCIÓN 4: VALIDACIONES INDEPENDIENTES PARA AGREGAR ---
def validar_codigo(codigo, dicc_prendas):
    cod_limpio = codigo.strip().upper()
    if cod_limpio == "":
        return False
    if buscar_codigo(cod_limpio, dicc_prendas):
        return False
    return True

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_talla(talla):
    return talla.strip() != ""

def validar_color(color):
    return color.strip() != ""

def validar_material(material):
    return material.strip() != ""

def validar_unisex(es_unisex):
    return es_unisex.strip().lower() in ['s', 'n']

def validar_precio(precio_str):
    try:
        val = int(precio_str)
        return val > 0
    except ValueError:
        return False

def validar_unidades(unidades_str):
    try:
        val = int(unidades_str)
        return val >= 0
    except ValueError:
        return False


# --- OPCIÓN 4: AGREGAR PRENDA ---
def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, dicc_prendas, dicc_bodega):
    """Inserta la prenda validada en ambos diccionarios."""
    codigo_up = codigo.strip().upper()
    
    # Doble verificación de código por seguridad
    if buscar_codigo(codigo_up, dicc_prendas):
        return False
        
    # Conversión del booleano unisex
    es_unisex_bool = True if es_unisex.strip().lower() == 's' else False
    
    # Guardar en diccionario prendas
    dicc_prendas[codigo_up] = [
        nombre.strip(), 
        categoria.strip(), 
        talla.strip(), 
        color.strip(), 
        material.strip(), 
        es_unisex_bool
    ]
    
    # Guardar en diccionario bodega
    dicc_bodega[codigo_up] = [int(precio), int(unidades)]
    return True


# --- OPCIÓN 5: ELIMINAR PRENDA ---
def eliminar_prenda(codigo, dicc_prendas, dicc_bodega):
    """Elimina los registros de la prenda en ambos diccionarios si existe."""
    codigo_up = codigo.upper()
    if buscar_codigo(codigo_up, dicc_prendas):
        del dicc_prendas[codigo_up]
        del dicc_bodega[codigo_up]
        return True
    return False

# 3. PROGRAMA PRINCIPAL
def main():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de prendas por rango de precio")
        print("3. Actualizar precio de prenda")
        print("4. Agregar prenda")
        print("5. Eliminar prenda")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()
        if opcion is None:
            continue
            
        if opcion == 1:
            cat = input("Ingrese categoría a consultar: ")
            unidades_categoria(cat, prendas, bodega)
            
        elif opcion == 2:
            # Validación de entradas numéricas en el programa principal
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("Debe ingresar valores lógicos (mayores que cero y mínimo menor o igual al máximo)")
                        continue
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            busqueda_precio(p_min, p_max, prendas, bodega)
            
        elif opcion == 3:
            while True:
                cod = input("Ingrese código de la prenda: ")
                nuevo_p_str = input("Ingrese nuevo precio: ")
                
                # Validar que sea un entero positivo
                if nuevo_p_str.isdigit() and int(nuevo_p_str) > 0:
                    nuevo_p = int(nuevo_p_str)
                    
                    if actualizar_precio(cod, nuevo_p, prendas, bodega):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser un número entero mayor a cero.")
                
                # Pregunta de repetición de flujo
                otra = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if otra != 's':
                    break
                    
        elif opcion == 4:
            # Solicitud y validación paso a paso en el flujo principal
            cod = input("Ingrese código de la prenda: ")
            nombre = input("Ingrese nombre: ")
            cat = input("Ingrese categoría: ")
            talla = input("Ingrese talla: ")
            color = input("Ingrese color: ")
            material = input("Ingrese material: ")
            unisex = input("¿Es unisex? (s/n): ")
            precio = input("Ingrese precio: ")
            unidades = input("Ingrese unidades: ")
            
            # Verificación ordenada con funciones de validación
            if not validar_codigo(cod, prendas):
                print("Error: Código inválido o ya existente.")
            elif not validar_nombre(nombre):
                print("Error: El nombre no puede estar vacío.")
            elif not validar_categoria(cat):
                print("Error: La categoría no puede estar vacía.")
            elif not validar_talla(talla):
                print("Error: La talla no puede estar vacía.")
            elif not validar_color(color):
                print("Error: El color no puede estar vacío.")
            elif not validar_material(material):
                print("Error: El material no puede estar vacío.")
            elif not validar_unisex(unisex):
                print("Error: Para unisex ingrese únicamente 's' o 'n'.")
            elif not validar_precio(precio):
                print("Error: El precio debe ser un número entero mayor que cero.")
            elif not validar_unidades(unidades):
                print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
            else:
                # Si todo es correcto, guardamos la prenda
                exito = agregar_prenda(cod, nombre, cat, talla, color, material, unisex, precio, unidades, prendas, bodega)
                if exito:
                    print("Prenda agregada")
                else:
                    print("El código ya existe")
                    
        elif opcion == 5:
            cod = input("Ingrese el código de la prenda a eliminar: ")
            if eliminar_prenda(cod, prendas, bodega):
                print("Prenda eliminada")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break

# Ejecución de la aplicación
if __name__ == "__main__":
    main()
