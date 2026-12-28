# Analise-Criminalidade-Londres

🚔 Análise de Criminalidade em Londres (BigQuery + Python + Power BI)

Projeto de ponta a ponta desenvolvido para extrair, processar e visualizar dados públicos de ocorrências criminais em Londres (bigquery-public-data.london_crime.crime_by_lsoa), transformando milhões de registros em um painel gerencial interativo.

🎯 Objetivo do Projeto

Analisar a evolução histórica, a distribuição geográfica e os tipos de crimes mais recorrentes nos distritos (boroughs) de Londres, fornecendo uma visão clara para apoiar estratégias de segurança pública e alocação de recursos.

🛠️ Arquitetura e Ferramentas

• Nuvem & Banco de Dados: Google BigQuery (SQL)
• Extração e Automação: Python (google-cloud-bigquery, pandas) via VS Code
• Tratamento e Visualização (BI): Power BI Desktop & Power Query

🔄 Etapas Desenvolvidas

1. Consulta em Nuvem (SQL / BigQuery): Acesso ao dataset público london_crime e estruturação de consultas agregadas para otimizar o volume de dados extraídos.
2. Integração via Python: Desenvolvimento do script bigquery_london_crime.py no VS Code para conectar ao Google Cloud, executar a query e exportar os dados tratados.
3. Modelagem no Power Query: Limpeza, agrupamento e tipagem das colunas no Power BI para garantir performance nos filtros.
4. Dashboard Interativo: Criação de painel com cartões de KPI, mapa geográfico, série temporal (linha), ranking por categoria (barras) e segmentadores dinâmicos por ano e tipo de crime.

💡 Principais Insights

• Volume Total: Mapeamento de 6,45 milhões de ocorrências registradas no período analisado.
• Concentração por Categoria: Identificação das naturezas criminais mais frequentes (como furtos e roubos) em comparação com ocorrências de menor incidência.
• Distribuição Geográfica e Temporal: Visualização dos distritos com maior índice de ocorrências e análise da variação anual por meio dos filtros interativos.

📊 Visualização do Projeto


Dashboard no Power BI


Consulta no Google BigQuery


📂 Estrutura do Repositório

• bigquery_london_crime.py: Script Python para conexão e extração dos dados no BigQuery.
• dashboard_crimes_londres.pbix: Arquivo editável do Power BI com o modelo de dados e visuais.
