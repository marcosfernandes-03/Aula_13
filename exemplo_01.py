import pandas as pd 

data = {
    'Nome': ['Ana', 'João', 'Maria'],
    'Idade':[23, 35, 29],
    'Gênero':['F', 'M', 'F'],
    'Altura':[1.70, 1.80, 1.65]
}

df = pd.DataFrame(data)


print(f'\n {df}')

print(30*'=')
print('variáveis quantitativas')
print('idades')
print(data['idade'])

print('alturas')
print(data['altura'])

#variáveis qualitativas
print(30*'=')
print('exibindo gêneros')
print(df['gênero'])

