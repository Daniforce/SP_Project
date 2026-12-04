from pathlib import Path
import time
import tenseal as ts

SCRIPT_DIR = Path(__file__).resolve().parent

# contexto público (sem chave privada)
with open(SCRIPT_DIR / "bfv_public_context.bin", "rb") as f:
    public_context = ts.context_from(f.read())

# vetores encriptados
with open(SCRIPT_DIR / "enc_bfv_salaries.bin", "rb") as f:
    enc_salaries = ts.bfv_vector_from(public_context, f.read())

with open(SCRIPT_DIR / "enc_bfv_remote.bin", "rb") as f:
    enc_remote = ts.bfv_vector_from(public_context, f.read())

# Oper. homomórficas (Adição + Multiplicação) e medição de tempo
# Nota: BFV opera apenas sobre inteiros (módulo plain_modulus), pelo que a divisão por n para a média é feita após desencriptar.
t0 = time.perf_counter()

# Adição (soma total dos salários)
enc_sum = enc_salaries.sum()

# Multiplicação entre vetores + Adição
# Total gasto (salário * remote_ratio; divisão por 100 feita após desencriptar)
enc_remote_weighted = (enc_salaries * enc_remote).sum()

t_calc = time.perf_counter() - t0

# guardar resultados encript.
with open(SCRIPT_DIR / "res_bfv_sum.bin", "wb") as f:
    f.write(enc_sum.serialize())

with open(SCRIPT_DIR / "res_bfv_remote_total.bin", "wb") as f:
    f.write(enc_remote_weighted.serialize())

print(f"[BFV Data Anal.] Operações concluídas (dados cifrados em {t_calc:.4f}s)")
