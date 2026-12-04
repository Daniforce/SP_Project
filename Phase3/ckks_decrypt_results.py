import time
import pandas as pd
import tenseal as ts
from ckks_data_holder import decrypt

# Carregar contexto com chave privada
with open("ckks_secret_context.bin", "rb") as f:
    secret_context = ts.context_from(f.read())

# Desencriptar e medir tempo
t0 = time.perf_counter()
res_sum = decrypt("res_ckks_sum.bin", secret_context)[0]
res_mean = decrypt("res_ckks_mean.bin", secret_context)[0]
res_remote = decrypt("res_ckks_remote_total.bin", secret_context)[0] / 100.0
t_dec = time.perf_counter() - t0

# Comparar com calculo em claro
df = pd.read_csv("Refreshed_dataset.csv")
real_sum = df["salary_in_usd"].sum()
real_mean = df["salary_in_usd"].mean()
real_remote = (df["salary_in_usd"] * df["remote_ratio"]).sum() / 100.0

print(f"\n[CKKS Data Holder] Desencriptação concluída em {t_dec:.4f}s\n")
print(f"Soma Salários     -> FHE: {res_sum:,.2f} | Real: {real_sum:,.2f}")
print(f"Média Salarial    -> FHE: {res_mean:,.2f} | Real: {real_mean:,.2f}")
print(f"Total Remoto ($)  -> FHE: {res_remote:,.2f} | Real: {real_remote:,.2f}")