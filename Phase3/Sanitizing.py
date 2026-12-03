import pandas as pd

# Carrega o csv
df = pd.read_csv('Original_dataset.csv')

# Filtrar
df_limpo = df[df['work_year'] == 2024][['salary_in_usd', 'remote_ratio']].dropna().head(1000)

# Deixar só inteiros 
df_limpo['salary_in_usd'] = df_limpo['salary_in_usd'].astype(int)
df_limpo['remote_ratio'] = df_limpo['remote_ratio'].astype(int)

#Guardar o dataset
df_limpo.to_csv('Refreshed_dataset.csv', index=False)