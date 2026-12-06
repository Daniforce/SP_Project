import time
import pandas as pd
import tenseal as ts

def create_ckks_context():
    context = ts.context(
        ts.SCHEME_TYPE.CKKS,
        poly_modulus_degree=8192,                            # Configuraçao default para CKKS no tenseal
        coeff_mod_bit_sizes=[60, 40, 40, 60]
    )
    context.generate_galois_keys()
    context.global_scale = 2**40
    return context

def encrypt(values, filename, context):
    """Recebe uma lista de valores e guarda o vetor encriptado no ficheiro especificado."""
    enc_vector = ts.ckks_vector(context, values)
    with open(filename, "wb") as f:
        f.write(enc_vector.serialize())

def decrypt(filename, secret_context):
    """Lê o ficheiro com os resultados encriptados, desencripta e imprime os resultados."""
    with open(filename, "rb") as f:
        enc_result = ts.ckks_vector_from(secret_context, f.read())
    result = enc_result.decrypt()
    print(result)
    return result

if __name__ == "__main__":
    df = pd.read_csv("Refreshed_dataset.csv")
    salaries = df["salary_in_usd"].tolist()            # Ler o dataset
    remote_ratios = df["remote_ratio"].tolist()

    # gerar contexto e guardar chaves (pública para o Analyzer, privada para o Holder)
    context = create_ckks_context()
    with open("ckks_public_context.bin", "wb") as f:
        f.write(context.serialize(save_secret_key=False))
    with open("ckks_secret_context.bin", "wb") as f:
        f.write(context.serialize(save_secret_key=True))

    # Encriptar as listas e medir tempo
    t0 = time.perf_counter()
    encrypt(salaries, "enc_salaries.bin", context)
    encrypt(remote_ratios, "enc_remote.bin", context)
    t_enc = time.perf_counter() - t0

    print(f"[CKKS Data Holder] Dados encriptados com sucesso em {t_enc:.4f}s.")