import pandas as pd

df = pd.read_csv('src/dados_eleicao.csv', encoding="utf-8")

print(df.head())

votos_candidato = df['Candidato'].value_counts()
votos = votos_candidato.sum()
votos_porcentagem = (votos_candidato / votos) * 100
vencedor = votos_candidato.idxmax()

lista_candidatos = ""

for candidato, quantidade in votos_candidato.items():
    porcentagem = votos_porcentagem[candidato]

    lista_candidatos += f"{candidato}: {porcentagem:.1f}% ({quantidade})\n"
    

tabela = f'''Resultados Eleitorais
-------------------------
Total de votos: {votos}
-------------------------
{lista_candidatos.strip()}
-------------------------
Vencedor: {vencedor}
-------------------------'''

print(tabela)

with open('src/resultado_eleicoes.txt', "w", encoding="utf-8") as f:
    f.write(tabela)