import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # backend sin ventana, solo para guardar archivos
import matplotlib.pyplot as plt

ARCHIVO_ENTRADA = "peliculas.csv"
ARCHIVO_SALIDA = "peliculas_resultado.csv"


df = pd.read_csv(ARCHIVO_ENTRADA)



resultado = df[["titulo", "genero", "calificacion"]].copy()


resultado["clásica"] = np.where(df["anio"] < 1995, "Sí", "No")


cal = resultado["calificacion"]
resultado["Apreciación"] = np.select(
    [cal > 8.5, cal >= 7.0, cal >= 5.0, cal >= 3.0],
    ["Excelente", "Buena", "Regular", "Mala"],
    default="Pésima",
)


resultado.to_csv(ARCHIVO_SALIDA, index=False, encoding="utf-8-sig")
print(resultado.head(10))


promedio = resultado.groupby("genero")["calificacion"].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 6))
promedio.plot(kind="bar", color="steelblue", edgecolor="black")
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCalificaciones.png", dpi=150)
plt.close()


cantidad = resultado["genero"].value_counts()
plt.figure(figsize=(10, 6))
cantidad.plot(kind="bar", color="seagreen", edgecolor="black")
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCantidad.png", dpi=150)
plt.close()

print("\nArchivos generados:", ARCHIVO_SALIDA, "generosCalificaciones.png", "generosCantidad.png")
