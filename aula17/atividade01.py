from sqlalchemy import create_engine
import pandas as pd 

host = 'localhost'
user = 'root'
password = ''
database = 'base_pedidos'

engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

#conectando no banco

try:
    df_cliente = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)

    #print(df_cliente.head())

except Exception as e:
    print(f'Falha na conexão {e} ')

# merge mescla as tabelas

try:
    df_merge1 = pd.merge(df_itens, df_produtos, on= 'codigo_produto' )
    df_merge2 = pd.merge(df_merge1, df_pedidos, on= 'codigo_pedido' )
    df_final = pd.merge(df_merge2, df_cliente, on= 'codigo_cliente' )

    sao_paulo = df_final[df_final['cidade']== 'Sao Paulo']


    print(sao_paulo[['nome', 'sobrenome', 'cidade', 'codigo_pedido', 'data_pedido', 'produto', 'valor' ]])
    
    
except Exception as e:
    print(f'Erro no tratamento dos dados {e}')

    