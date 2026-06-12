from sqlalchemy import create_engine
import pandas as pd
host = 'localhost'
user = 'root'
password = ''
database = 'aulaPandas'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

df = pd.read_sql("Select * from odontologia", con=engine)
#print(df.to_string())
print(df)