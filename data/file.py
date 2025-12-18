import json
import random
import os
from faker import Faker
from tqdm import tqdm

fake = Faker("es_ES")

# ---------- CATÁLOGOS DE CIUDADES SUCIAS ----------
CIUDADES_VARIANTES = [
    ("Madrid", ["Madrid", "madrid", "MADRID", " Madird ", "Madríd", "Mardid"]),
    ("Barcelona", ["Barcelona", "barcelona", "BARCELONA", " Barna ", "Barselona", "Barcelon"]),
    ("Valencia", ["Valencia", "valencia", "VALÈNCIA", " València ", "Valensia", "Valncia"]),
    ("Sevilla", ["Sevilla", "sevilla", "SEVILLA", " SeviIla ", "Sevila", "Sevilla "]),
    ("Bilbao", ["Bilbao", "bilbao", "BILBAO", " Bilbo ", "BIlbao", "Bilbao  "]),
    ("Zaragoza", ["Zaragoza", "zaragoza", "ZARAGOZA", "Saragosa", "Zaragozza", " Zaragoza "]),
]

def elegir_ciudad_sucia() -> str:
    _, variantes = random.choice(CIUDADES_VARIANTES)
    pesos = []
    for v in variantes:
        if v.strip() in ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Zaragoza"]:
            pesos.append(2)
        else:
            pesos.append(6)
    return random.choices(variantes, weights=pesos, k=1)[0]

def fecha_compra_sucia():
    dt = fake.date_time_between(start_date="-2y", end_date="now")

    formatos = [
        "iso", "yyyy-mm-dd", "dd/mm/yyyy",
        "mm/dd/yyyy", "dd-mm-yy",
        "texto_es", "con_hora_es"
    ]

    if random.random() < 0.02:
        return random.choice([
            "32/13/2025", "2025-99-99",
            "ayer", "", None
        ])

    f = random.choice(formatos)

    if f == "iso":
        return dt.isoformat()
    if f == "yyyy-mm-dd":
        return dt.strftime("%Y-%m-%d")
    if f == "dd/mm/yyyy":
        return dt.strftime("%d/%m/%Y")
    if f == "mm/dd/yyyy":
        return dt.strftime("%m/%d/%Y")
    if f == "dd-mm-yy":
        return dt.strftime("%d-%m-%y")
    if f == "texto_es":
        meses = [
            "enero", "febrero", "marzo", "abril", "mayo", "junio",
            "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
        ]
        return f"{dt.day} de {meses[dt.month-1]} de {dt.year}"
    if f == "con_hora_es":
        return dt.strftime("%d/%m/%Y %H:%M")

    return dt.isoformat()

def generar_registro(i: int) -> dict:
    return {
        "id": i,
        "nombre": fake.name(),
        "email": fake.email(),
        "fecha_compra": fecha_compra_sucia(),
        "ciudad": elegir_ciudad_sucia(),
        "producto_id": random.randint(1, 100_000),
        "categoria": random.choice(["A", "B", "C", "D"]),
        "importe": round(random.uniform(5, 2000), 2),
        "cantidad": random.randint(1, 10),
        "metodo_pago": random.choice(["tarjeta", "paypal", "transferencia", "bizum"]),
    }

# --------------------------------------------------------------
# 1. Estimar tamaño promedio de un registro
# --------------------------------------------------------------
def estimar_tamano_registro(muestras=5000):
    total = 0
    for i in range(muestras):
        r = generar_registro(i)
        total += len(json.dumps(r, ensure_ascii=False)) + 1
    return total / muestras

# --------------------------------------------------------------
# 2. Generar archivo JSONL con barra de progreso
# --------------------------------------------------------------
def generar_archivo_jsonl_unico(nombre_archivo, objetivo_gb=0.5):
    objetivo_bytes = objetivo_gb * (1024 ** 3)

    print("Estimando tamaño promedio de los registros...")
    tam_prom = estimar_tamano_registro()
    print(f"Tamaño promedio: {tam_prom:.2f} bytes")

    total_registros = int(objetivo_bytes / tam_prom)
    print(f"Registros estimados: {total_registros:,}\n")

    with open(nombre_archivo, "w", encoding="utf-8") as f:
        for i in tqdm(
            range(total_registros),
            desc="Generando archivo",
            unit="reg"
        ):
            linea = json.dumps(generar_registro(i), ensure_ascii=False)
            f.write(linea + "\n")

    tam_final = os.path.getsize(nombre_archivo)
    print(f"\nArchivo generado: {nombre_archivo}")
    print(f"Tamaño final: {tam_final / (1024**2):.2f} MB")

# --------------------------------------------------------------
# Ejecutar
# --------------------------------------------------------------
if __name__ == "__main__":
    generar_archivo_jsonl_unico("datos_500mb.jsonl", objetivo_gb=0.5)