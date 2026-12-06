from pathlib import Path
import time
import pandas as pd
import tenseal as ts

SCRIPT_DIR = Path(__file__).resolve().parent
DATASET_PATH = SCRIPT_DIR.parent / "Refreshed_dataset.csv"

def create_bfv_context():
    context = ts.context(
        ts.SCHEME_TYPE.BFV,
        poly_modulus_degree=8192,
        plain_modulus=68720050177  # Primo congruente com 1 mod (2*8192) para batching e > soma máxima (~3.79e9)
    )
    context.generate_galois_keys()
    return context

def encrypt(values, filename, context):
    """Recebe uma lista de inteiros e guarda o vetor encriptado no ficheiro especificado."""
    enc_vector = ts.bfv_vector(context, values)
    with open(filename, "wb") as f:
        f.write(enc_vector.serialize())

def decrypt(filename, secret_context):
    """Lê o ficheiro com os resultados encriptados, desencripta e devolve os valores."""
    with open(filename, "rb") as f:
        enc_result = ts.bfv_vector_from(secret_context, f.read())
    result = enc_result.decrypt()
    print(result)
    return result

if __name__ == "__main__":
    df = pd.read_csv(DATASET_PATH)
    salaries = df["salary_in_usd"].astype(int).tolist()            # Ler o dataset (BFV usa inteiros)
    remote_ratios = df["remote_ratio"].astype(int).tolist()

    # gerar contexto e guardar chaves (pública para o Analyzer, privada para o Holder)
    context = create_bfv_context()
    with open(SCRIPT_DIR / "bfv_public_context.bin", "wb") as f:
        f.write(context.serialize(save_secret_key=False))
    with open(SCRIPT_DIR / "bfv_secret_context.bin", "wb") as f:
        f.write(context.serialize(save_secret_key=True))

    # Encriptar as listas e medir tempo
    t0 = time.perf_counter()
    encrypt(salaries, SCRIPT_DIR / "enc_bfv_salaries.bin", context)
    encrypt(remote_ratios, SCRIPT_DIR / "enc_bfv_remote.bin", context)
    t_enc = time.perf_counter() - t0

    print(f"[BFV Data Holder] Dados encriptados com sucesso em {t_enc:.4f}s.")
