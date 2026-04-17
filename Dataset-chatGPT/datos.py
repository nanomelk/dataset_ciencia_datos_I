import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# -----------------------------
# CONFIGURACIÓN
# -----------------------------
np.random.seed(42)
random.seed(42)

dias = 60  # 2 meses
fecha_inicio = datetime(2026, 1, 1)

# -----------------------------
# MAESTROS
# -----------------------------

productos = [
    {"id": 1, "nombre": "Elevadora de masa", "tipo": "simple"},
    {"id": 2, "nombre": "Carrusel enfriador", "tipo": "complejo"}
]

operarios = [
    {"id": 1, "nombre": "Juan", "exp": "junior", "turno": "mañana"},
    {"id": 2, "nombre": "Pedro", "exp": "semi", "turno": "tarde"},
    {"id": 3, "nombre": "Luis", "exp": "senior", "turno": "mañana"},
    {"id": 4, "nombre": "Carlos", "exp": "semi", "turno": "tarde"},
    {"id": 5, "nombre": "Miguel", "exp": "junior", "turno": "mañana"},
]

materiales = [
    {"id": 1, "nombre": "acero inoxidable", "cat": "estructural", "costo": 5},
    {"id": 2, "nombre": "ruleman", "cat": "mecanico", "costo": 10},
    {"id": 3, "nombre": "tornillos", "cat": "fijacion", "costo": 0.5},
    {"id": 4, "nombre": "banda transportadora", "cat": "transporte", "costo": 50},
    {"id": 5, "nombre": "cableado", "cat": "electrico", "costo": 2},
    {"id": 6, "nombre": "componentes electricos", "cat": "electrico", "costo": 100},
    {"id": 7, "nombre": "perfiles metalicos", "cat": "estructural", "costo": 4},
    {"id": 8, "nombre": "chapa acero", "cat": "estructural", "costo": 3},
]

# recetas (BOM)
recetas = {
    1: {1:100, 7:50, 2:4, 3:80, 4:1, 5:10},  # elevadora
    2: {1:250, 8:100, 7:120, 2:12, 3:200, 4:2, 5:25, 6:1}  # carrusel
}

# stock inicial
stock = {m["id"]: random.randint(500, 1000) for m in materiales}

# -----------------------------
# GENERACIÓN
# -----------------------------

rows = []

for d in range(dias):
    fecha = fecha_inicio + timedelta(days=d)

    for _ in range(random.randint(5, 10)):

        prod = random.choice(productos)
        op = random.choice(operarios)

        cantidad = random.randint(1, 3)
        horas = round(random.uniform(4, 10), 2)

        # caos moderado
        if random.random() < 0.1:
            cantidad = 0
        if random.random() < 0.05:
            op["id"] = None

        eficiencia = cantidad / horas if horas > 0 else 0

        for mat_id, base in recetas[prod["id"]].items():

            mat = next(m for m in materiales if m["id"] == mat_id)

            consumo = base * cantidad * random.uniform(0.9, 1.1)

            stock_antes = stock[mat_id]
            stock[mat_id] -= consumo
            stock_despues = stock[mat_id]

            costo_total = consumo * mat["costo"]

            rows.append({
                "fecha": fecha,
                "producto_id": prod["id"],
                "producto_nombre": prod["nombre"],
                "tipo_producto": prod["tipo"],
                "operario_id": op["id"],
                "operario_nombre": op["nombre"],
                "experiencia_operario": op["exp"],
                "turno": op["turno"],
                "cantidad_producida": cantidad,
                "horas_trabajadas": horas,
                "eficiencia": round(eficiencia, 2),
                "material_id": mat_id,
                "material_nombre": mat["nombre"],
                "categoria_material": mat["cat"],
                "cantidad_material_usado": round(consumo, 2),
                "costo_unitario_material": mat["costo"],
                "costo_total_material": round(costo_total, 2),
                "stock_antes": round(stock_antes, 2),
                "stock_despues": round(stock_despues, 2),
                "desvio_consumo": round(consumo - base*cantidad, 2)
            })

# -----------------------------
# DATAFRAME FINAL
# -----------------------------

df = pd.DataFrame(rows)

# guardar CSV
df.to_csv("dataset_produccion_integrado.csv", index=False)

print("Dataset generado correctamente")
df.head()