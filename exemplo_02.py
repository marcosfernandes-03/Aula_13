#pip install pandas
#pip install openpyxl
import pandas as pd 


df = pd.read_excel('vendas_eletronicos.xlsx')

print(df)
print(df.head(10))
print(df.columns) #imprime as colunas

#maior valor
print(f'maior valor {df["Faturamento Total (R$)"].max()}')

#menor valor
print(f'menor valor: {df["Faturamento Total (R$)"].min()}')

#total de unidades vendidas
print(f'total de unidades {df["Unidades Vendidas"].sum()}')

#média dos preços
print(f'média dos preços {df["Preço por Unidade (R$)"].mean()}')

#apenas valores acima de 60000
print(f'mostrar faturamento acima de 60000 {df[df["Faturamento Total (R$)"] > 60000]}')


#organizar a qtd_vendida em ordem crescente
df_qtd_vendida_organizada = df.sort_values(by='Unidades Vendidas', ascending=True)
print('Unidades Vendidas Organizadas')
print(df_qtd_vendida_organizada)

print('somente os valores das unidades vendidas organizadas')
print(df_qtd_vendida_organizada.values)