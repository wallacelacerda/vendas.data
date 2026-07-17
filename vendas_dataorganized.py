import pandas as pd 
 
# Primeiro Exercício
 
df = pd.read_csv("vendas_dataorganized.csv")

variaveis_quantitativas = df.select_dtypes(include=["number"])

print(variaveis_quantitativas.columns) 
 

# Segundo Exercício 

import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("vendas_dataorganized.csv")

coluna = "vendas_diarias"

Q1 = df [coluna].quantile(.025)
Q2 = df [coluna].quantile(0.50)
Q3 = df [coluna].quantile(0.75)

print(f"Q1:{Q1:2f}")
print(f"Q2 (Mediana): {Q2: 2f}")
print(f"Q3: {Q3: 2f}")

# Plot da distruibuição #
plt.figure(figsize=(10,6))

sns.histplot(df[coluna] , bins=30, kde=True, color="skyblue")

# Linhas dos Quartis #
plt.axvline(Q1, color="green" , linestyle="--" , linewidth=2, label=f"Q1 = {Q1:2f}")
plt.axvline(Q2, color="red", linestyle="--" , linewidth=2, label=f"Q2 = {Q2:2f}")
plt.axvline(Q3, color="purple", linestyle="--" , linewidth=2, label=f"Q3 = {Q3:2f}")

plt.title("Distribuição da variável")
plt.xlabel(coluna)
plt.ylabel("Frequência")
plt.legend()
plt.grid(alpha=0.3)

plt.show()

# Boxplot #

plt.figure(figsize=(10,2))

sns.boxplot(x=df[coluna], color="ligthtgreen")
plt.title("Boxplot da Distribuição")
plt.show()

# Terceiro Exercício 

import pandas as pd 

df = pd.read_csv("vendas_dataorganized.csv")

media = df.mean(numeric_only=True)

variancia = df.var(numeric_only=True)

desvio_padrao = df.std(numeric_only=True)

print("Média:")
print(media)

print("\nVariância:")
print(variancia)

print("\nDesvio Padrão")
print(desvio_padrao)

# Quarto Exercício 

import pandas as pd

# Carregar os dados
df = pd.read_excel("dados.xlsx")

# Coluna numérica a ser analisada
coluna = "valor"

diagnostico = {
    "Média": df[coluna].mean(),
    "Mediana": df[coluna].median(),
    "Desvio Padrão": df[coluna].std(),
    "Variância": df[coluna].var(),
    "Mínimo": df[coluna].min(),
    "Máximo": df[coluna].max(),
    "Amplitude": df[coluna].max() - df[coluna].min(),
    "Coeficiente de Variação (%)": (df[coluna].std() / df[coluna].mean()) * 100
}

resultado = pd.DataFrame(diagnostico, index=["Indicador"]).T
print(resultado)