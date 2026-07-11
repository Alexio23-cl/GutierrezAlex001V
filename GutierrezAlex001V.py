"""
StyleShop - Sistema de administracion de catalogo y stock
Evaluacion Final Transversal
orientada a objetos con una clase Prenda,
manteniendo los diccionarios como estructura de almacenamiento central.
"""


class Prenda:
    """Representa los datos de catalogo de una prenda (sin precio/unidades)."""

    def __init__(self, nombre, categoria, talla, color, material, es_unisex):
        self.nombre = nombre
        self.categoria = categoria
        self.talla = talla
        self.color = color
        self.material = material
        self.es_unisex = es_unisex

    def como_lista(self):
        """Convierte los atributos a la lista que se guarda en el diccionario."""
        return [self.nombre, self.categoria, self.talla,
                self.color, self.material, self.es_unisex]

    def pertenece_a_categoria(self, categoria):
        return self.categoria.lower() == categoria.lower()


# ============================================================
# VALIDACIONES DE CAMPOS
# ============================================================

def validar_texto(dato):
    return dato.strip() != ""


def validar_precio(precio):
    return isinstance(precio, int) and precio > 0


def validar_unidades(unidades):
    return isinstance(unidades, int) and unidades >= 0


def validar_es_unisex(dato):
    return dato.strip().lower() in ("s", "n")


def buscar_codigo(codigo, d_prendas):
    """Retorna el código real guardado en el diccionario (respetando su
    mayúscula/minúscula original) si existe, o None si no se encuentra."""
    codigo_normalizado = codigo.upper()
    for cod in d_prendas:
        if cod.upper() == codigo_normalizado:
            return cod
    return None


def validar_codigo(codigo, d_prendas):
    return validar_texto(codigo) and buscar_codigo(codigo, d_prendas) is None


# ============================================================
# LECTURA DE DATOS DEL TECLADO
# ============================================================

def leer_opcion():
    opcion = None
    while opcion is None:
        try:
            valor = int(input("Ingrese opción: "))
            opcion = valor if valor in range(1, 7) else None
        except ValueError:
            opcion = None
        if opcion is None:
            print("Debe seleccionar una opción válida")
    return opcion


def leer_entero(mensaje):
    try:
        return int(input(mensaje))
    except ValueError:
        return None


# ============================================================
# OPCIÓN 1 - UNIDADES POR CATEGORÍA
# ============================================================

def unidades_categoria(categoria, d_prendas, d_bodega):
    total = 0
    for codigo, datos in d_prendas.items():
        prenda = Prenda(*datos)
        if prenda.pertenece_a_categoria(categoria):
            total += d_bodega[codigo][1]
    print(f"El total de unidades disponibles es: {total}")


# ============================================================
# OPCIÓN 2 - BÚSQUEDA POR RANGO DE PRECIO
# ============================================================

def busqueda_precio(p_min, p_max, d_prendas, d_bodega):
    encontradas = {}
    for codigo, (precio, unidades) in d_bodega.items():
        if p_min <= precio <= p_max and unidades != 0:
            nombre = d_prendas[codigo][0]
            encontradas[nombre] = codigo

    if not encontradas:
        print("No hay prendas en ese rango de precios.")
        return

    nombres_ordenados = sorted(encontradas.keys())
    resultado = [f"{nombre}--{encontradas[nombre]}" for nombre in nombres_ordenados]
    print(f"Las prendas encontradas son: {resultado}")


# ============================================================
# OPCIÓN 3 - ACTUALIZAR PRECIO
# ============================================================

def actualizar_precio(codigo, nuevo_precio, d_prendas, d_bodega):
    cod_real = buscar_codigo(codigo, d_prendas)
    if cod_real is None:
        return False
    d_bodega[cod_real][0] = nuevo_precio
    return True


# ============================================================
# OPCIÓN 4 - AGREGAR PRENDA
# ============================================================

def agregar_prenda(codigo, prenda, precio, unidades, d_prendas, d_bodega):
    """prenda es una instancia de la clase Prenda."""
    if buscar_codigo(codigo, d_prendas) is not None:
        return False
    d_prendas[codigo] = prenda.como_lista()
    d_bodega[codigo] = [precio, unidades]
    return True


# ============================================================
# OPCIÓN 5 - ELIMINAR PRENDA
# ============================================================

def eliminar_prenda(codigo, d_prendas, d_bodega):
    cod_real = buscar_codigo(codigo, d_prendas)
    if cod_real is None:
        return False
    del d_prendas[cod_real]
    del d_bodega[cod_real]
    return True


# ============================================================
# MENÚ Y PROGRAMA PRINCIPAL
# ============================================================

def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")


def solicitar_rango_precio():
    p_min = p_max = None
    valido = False
    while not valido:
        p_min = leer_entero("Ingrese precio mínimo: ")
        p_max = leer_entero("Ingrese precio máximo: ") if p_min is not None else None
        condiciones = (
            p_min is not None and p_max is not None
            and p_min >= 0 and p_max >= 0 and p_min <= p_max
        )
        if condiciones:
            valido = True
        else:
            print("Debe ingresar valores enteros")
    return p_min, p_max


def solicitar_nueva_prenda(d_prendas):
    """Pide todos los campos, valida y retorna (codigo, Prenda, precio, unidades)
    o None si algún dato no es válido (imprimiendo el error correspondiente)."""
    codigo = input("Ingrese código de la prenda: ")
    nombre = input("Ingrese nombre: ")
    categoria = input("Ingrese categoría: ")
    talla = input("Ingrese talla: ")
    color = input("Ingrese color: ")
    material = input("Ingrese material: ")
    unisex_txt = input("¿Es unisex? (s/n): ")
    precio = leer_entero("Ingrese precio: ")
    unidades = leer_entero("Ingrese unidades: ")

    errores = {
        "El código no es válido o ya existe": not validar_codigo(codigo, d_prendas),
        "El nombre no es válido": not validar_texto(nombre),
        "La categoría no es válida": not validar_texto(categoria),
        "La talla no es válida": not validar_texto(talla),
        "El color no es válido": not validar_texto(color),
        "El material no es válido": not validar_texto(material),
        "El valor de unisex no es válido": not validar_es_unisex(unisex_txt),
        "El precio no es válido": precio is None or not validar_precio(precio),
        "Las unidades no son válidas": unidades is None or not validar_unidades(unidades),
    }

    for mensaje, hay_error in errores.items():
        if hay_error:
            print(mensaje)
            return None

    es_unisex = unisex_txt.strip().lower() == "s"
    prenda = Prenda(nombre, categoria, talla, color, material, es_unisex)
    return codigo, prenda, precio, unidades


def main():
    prendas = {
        'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False],
    }

    bodega = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(categoria, prendas, bodega)

        elif opcion == 2:
            p_min, p_max = solicitar_rango_precio()
            busqueda_precio(p_min, p_max, prendas, bodega)

        elif opcion == 3:
            seguir = True
            while seguir:
                codigo = input("Ingrese código de la prenda: ")
                nuevo_precio = leer_entero("Ingrese nuevo precio: ")
                if nuevo_precio is None or nuevo_precio <= 0:
                    print("Debe ingresar un precio entero positivo")
                elif actualizar_precio(codigo, nuevo_precio, prendas, bodega):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                seguir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower() == "s"

        elif opcion == 4:
            resultado = solicitar_nueva_prenda(prendas)
            if resultado is not None:
                codigo, prenda, precio, unidades = resultado
                if agregar_prenda(codigo, prenda, precio, unidades, prendas, bodega):
                    print("Prenda agregada")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de la prenda a eliminar: ")
            if eliminar_prenda(codigo, prendas, bodega):
                print("Prenda eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()