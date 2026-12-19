import pandas as pd
investigacao = pd.read_csv('dados/bronze/fraudTest.csv')

linhas_colunas = investigacao.shape
nomes = investigacao.columns

print (linhas_colunas)
print (nomes)
