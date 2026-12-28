# bigquey_london_crime.py

import pandas as pd
from google.cloud import bigquery

# ==========================================
# 1. CONEXÃO COM O BIGQUERY
# ==========================================
# Substitua pelo ID do seu projeto criado no Passo 1
PROJECT_ID = "projeto-crimes-londres-517722"
client = bigquery.Client(project=PROJECT_ID)

# ==========================================
# 2. EXECUÇÃO DAS CONSULTAS (EXTRAÇÃO E VALIDAÇÃO)
# ==========================================
# Query para verificar valores nulos e volume total
query_validacao = """
SELECT 
    COUNT(*) AS total_registros,
    COUNTIF(borough IS NULL) AS nulos_bairro,
    COUNTIF(major_category IS NULL) AS nulos_categoria,
    COUNTIF(value IS NULL) AS nulos_valor
FROM `bigquery-public-data.london_crime.crime_by_lsoa`
"""

# Query consolidada para análise (agrupada para otimizar performance)
query_analise = """
SELECT 
    borough AS bairro,
    major_category AS categoria_principal,
    minor_category AS subcategoria,
    year AS ano,
    month AS mes,
    SUM(value) AS total_crimes
FROM `bigquery-public-data.london_crime.crime_by_lsoa`
WHERE value > 0
GROUP BY 1, 2, 3, 4, 5
"""

print("Executando validação dos dados...")
df_validacao = client.query(query_validacao).to_dataframe()
print(df_validacao)

print("\nExtraindo dados consolidados...")
df_crimes = client.query(query_analise).to_dataframe()

# ==========================================
# 3. MANIPULAÇÃO E CHECK DE CONSISTÊNCIA
# ==========================================
print("\nTipos de dados extraídos:")
print(df_crimes.dtypes)

# Criando coluna de Data (Ano-Mês-01) para facilitar análise temporal
df_crimes['data'] = pd.to_datetime(
    df_crimes['ano'].astype(str) + '-' + df_crimes['mes'].astype(str).str.zfill(2) + '-01'
)

print("\nAmostra dos dados tratados:")
print(df_crimes.head())