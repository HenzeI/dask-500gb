import dask.dataframe as dd
import threading
import time
import sys

def crono(stop_event):
    start = time.time()
    while not stop_event.is_set():
        elapsed = time.time() - start
        sys.stdout.write(f"\rTiempo: {elapsed:,.2f} s")
        sys.stdout.flush()
        time.sleep(0.1)
    print()

stop_event = threading.Event()
t = threading.Thread(target=crono, args=(stop_event,))


# -- Proceso --------------------------------------------
df = dd.read_json(
    "./datos_500mb.jsonl",
    lines=True,
    blocksize="48MB"    # 24, 32, 48, 64 funcionan
)

print("Número de particiones:", df.npartitions)

t.start()

resultado = df.nlargest(1, 'importe').compute()

print("\nCliente con el importe más alto:")
print(resultado)
# -------------------------------------------------------

stop_event.set()
t.join()



#media = df["importe"].mean()

#media_val = media.compute()

#print(f"Media importe: {media_val:.4f}")

#print(df.head())

#pdf = df.sample(frac=0.0001).compute()
#print(df)

#pdf2 = df.get_partition(0)["importe"].mean().compute()
#print(pdf2)