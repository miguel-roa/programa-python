"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 4: Videoteca digital
Estudiante: Miguel Ángel Roa Porras

El programa guarda el catálogo de una videoteca en una matriz y cuenta
cuántos títulos cumplen, al mismo tiempo, con una calificación mínima
y con un año de lanzamiento mínimo.
"""

# Posición de cada dato dentro de una fila de la matriz
TITULO = 0
ANIO = 1
CALIFICACION = 2
GENERO = 3


def crear_catalogo():
    """Crea y devuelve la matriz del catálogo.
    Formato de cada fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    """
    catalogo = [
        ["Interestelar", 2014, 8.7, "Ciencia ficción"],
        ["Parásitos", 2019, 8.5, "Drama"],
        ["Coco", 2017, 8.4, "Animación"],
        ["El viaje de Chihiro", 2001, 8.6, "Animación"],
        ["Gladiador", 2000, 8.5, "Acción"],
        ["Whiplash", 2014, 8.3, "Drama"],
        ["Oppenheimer", 2023, 8.3, "Biografía"],
        ["Mad Max: Furia en el camino", 2015, 7.9, "Acción"],
        ["Morbius", 2022, 5.2, "Acción"],
    ]
    return catalogo


def mostrar_catalogo(catalogo):
    """Muestra la matriz del catálogo en forma de tabla."""
    print("CATÁLOGO DE LA VIDEOTECA")
    print("-" * 70)
    print(f"{'Título':<30}{'Año':<8}{'Calif.':<8}{'Género'}")
    print("-" * 70)
    for fila in catalogo:
        print(f"{fila[TITULO]:<30}{fila[ANIO]:<8}{fila[CALIFICACION]:<8}{fila[GENERO]}")
    print("-" * 70)


def cumple_criterios(fila, umbral, anio_limite):
    """Devuelve True si el título tiene calificación >= umbral
    y año de lanzamiento >= anio_limite (las dos condiciones a la vez)."""
    return fila[CALIFICACION] >= umbral and fila[ANIO] >= anio_limite


def contar_titulos(catalogo, umbral, anio_limite):
    """Recorre la matriz y cuenta los títulos que cumplen ambos criterios."""
    contador = 0
    for fila in catalogo:
        if cumple_criterios(fila, umbral, anio_limite):
            contador += 1
    return contador


def pedir_numero(mensaje, minimo, maximo, entero):
    """Pide un número por teclado y repite la pregunta hasta que sea válido.
    Si entero es True pide un número entero; si no, un número decimal."""
    while True:
        texto = input(mensaje)
        try:
            if entero:
                valor = int(texto)
            else:
                valor = float(texto.replace(",", "."))
        except ValueError:
            print("Dato no válido: escribe un número.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"El valor debe estar entre {minimo} y {maximo}.")


def main():
    catalogo = crear_catalogo()
    mostrar_catalogo(catalogo)
    print()

    umbral = pedir_numero("Calificación mínima (1 a 10): ", 1, 10, False)
    anio_limite = pedir_numero("Año de lanzamiento límite (ej. 2015): ", 1900, 2100, True)

    total = contar_titulos(catalogo, umbral, anio_limite)

    print()
    print(f"Títulos con calificación >= {umbral} y año >= {anio_limite}:")
    for fila in catalogo:
        if cumple_criterios(fila, umbral, anio_limite):
            print(f" - {fila[TITULO]} ({fila[ANIO]}, calificación {fila[CALIFICACION]})")
    print()
    print(f"Total de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()
