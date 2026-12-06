
# Programa: Videoteca Digital
# Fase 5 - Evaluacion Final POA

# 1. Crear matriz con informacion de las peliculas
videoteca = [
    ["Inception", 2010, 9.0, "Ciencia ficcion"],
    ["Dune", 2021, 8.5, "Ciencia ficcion"],
    ["Oppenheimer", 2023, 9.0, "Drama"],
    ["Interstellar", 2014, 8.7, "Ciencia ficcion"],
    ["The Batman", 2022, 7.8, "Accion"],
    ["Avatar 2", 2022, 8.2, "Aventura"],
    ["Poor Things", 2023, 7.5, "Fantasia"]
]

# 2. Definir criterios de popularidad y actualidad
umbral_calificacion = 8.0
anio_limite = 2020

# 3. Funcion para contar peliculas que cumplen los criterios
def contar_titulos(matriz, umbral, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= umbral and pelicula[1] >= anio:
            contador += 1

    return contador

# 4. Llamar a la funcion
total = contar_titulos(
    videoteca,
    umbral_calificacion,
    anio_limite
)

# 5. Mostrar resultados
print("===== VIDEOTECA DIGITAL =====")
print("Calificacion minima:", umbral_calificacion)
print("Anio minimo:", anio_limite)
print("Total de titulos que cumplen ambos criterios:", total)
