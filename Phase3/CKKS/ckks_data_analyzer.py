from pathlib import Path
import time
import tenseal as ts

SCRIPT_DIR = Path(__file__).resolve().parent

#contexto público (sem chave privada)
with open(SCRIPT_DIR / "ckks_public_context.bin", "rb") as f:
    public_context = ts.context_from(f.read())

# vetores encriptados
with open(SCRIPT_DIR / "enc_salaries.bin", "rb") as f:
    enc_salaries = ts.ckks_vector_from(public_context, f.read())

with open(SCRIPT_DIR / "enc_remote.bin", "rb") as f:
    enc_remote = ts.ckks_vector_from(public_context, f.read())

n = enc_salaries.size()

# Oper. homomórficas (Adiçao + Multiplicaçao) e mediçao de tempo
t0 = time.perf_counter()

# Adiçao (soma total dos salários)
enc_sum = enc_salaries.sum()

# Multiplicaçao: Média salarial
enc_mean = enc_sum * (1.0 / n)

# multiplicaçao entre vetores + Adiçao
# Total gasto (salário * remote_ratio / 100)
enc_remote_weighted = (enc_salaries * enc_remote).sum()

t_calc = time.perf_counter() - t0

#guardar resultados encript.
with open(SCRIPT_DIR / "res_ckks_sum.bin", "wb") as f:
    f.write(enc_sum.serialize())

with open(SCRIPT_DIR / "res_ckks_mean.bin", "wb") as f:
    f.write(enc_mean.serialize())

with open(SCRIPT_DIR / "res_ckks_remote_total.bin", "wb") as f:
    f.write(enc_remote_weighted.serialize())

print(f"[CKKS Data Anal.] Operações concluídas (dados cifrados em {t_calc:.4f}s)")