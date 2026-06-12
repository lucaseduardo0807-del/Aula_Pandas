import pandas as pd

df = pd.read_csv('ClassicDisco.csv')

#print(df)
#print(df.to_string())
#print(df.tail())
#filtro = df['Artist']
#print(filtro.to_string(index=False))
#filtro = df[df['Year']>1980][['Year','Track']]
filtro = df[df['Artist']=="Aretha Franklin"][['Year','Track','Artist']]
print(filtro)