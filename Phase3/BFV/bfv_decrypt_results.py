from pathlib import Path
import time
import pandas as pd
import tenseal as ts
from bfv_data_holder import decrypt

SCRIPT_DIR = Path(__file__).resolve().parent
DATASET_PATH = SCRIPT_DIR.parent / "Refreshed_dataset.csv"

# Carregar contexto com chave privada
with open(SCRIPT_DIR / "bfv_secret_context.bin", "rb") as f:
    secret_context = ts.context_from(f.read())

# Desencriptar e medir tempo
t0 = time.perf_counter()
res_sum = decrypt(SCRIPT_DIR / "res_bfv_sum.bin", secret_context)[0]
res_remote = decrypt(SCRIPT_DIR / "res_bfv_remote_total.bin", secret_context)[0] / 100.0
t_dec = time.perf_counter() - t0

# Comparar com cálculo em claro
df = pd.read_csv(DATASET_PATH)
res_mean = res_sum / len(df)
real_sum = df["salary_in_usd"].sum()
real_mean = df["salary_in_usd"].mean()
real_remote = (df["salary_in_usd"] * df["remote_ratio"]).sum() / 100.0

print(f"\n[BFV Data Holder] Desencriptação concluída em {t_dec:.4f}s\n")
print(f"Soma Salários     -> FHE: {res_sum:,.2f} | Real: {real_sum:,.2f}")
print(f"Média Salarial    -> FHE: {res_mean:,.2f} | Real: {real_mean:,.2f}")
print(f"Total Remoto ($)  -> FHE: {res_remote:,.2f} | Real: {real_remote:,.2f}")
