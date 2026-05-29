from sqlalchemy import create_engine
import pandas as pd


host = "localhost"
user = "root"
password = ""
database = "bd_mod2_aula06"

engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}/{database}")

# Conectando banco
try:
    df_clientes = pd.read_sql("tb_clientes", engine)
    df_itens = pd.read_sql("tb_itens", engine)
    df_pedidos = pd.read_sql("tb_pedidos", engine)
    df_produtos = pd.read_sql("tb_produtos", engine)
    
    # print(df_clientes.head())
except Exception as e:
    print(f"Falha na conexão {e}")
    
# Juntando dataframes
try:
    df_merge1 = pd.merge(df_clientes, df_pedidos, on="codigo_cliente")
    df_merge2 = pd.merge(df_merge1, df_itens, on="codigo_pedido")
    df_merge3 = pd.merge(df_merge2, df_produtos, on="codigo_produto")
    
    # print(df_merge3)
    
    filtro = (
        (df_merge3["cidade"] == "Sao Paulo")
    )
    
    df_sao_paulo = df_merge3[filtro]
    

    print(
        df_sao_paulo[[
            "nome", "sobrenome", "cidade", #tb_cliente
            "codigo_pedido", #tb_itens
            "data_pedido", #tb_pedidos
            "produto", # tb_produtos
            "valor" # tb_pedidos
            
        ]]
    )


except Exception as e:
    print(f'Erro tratamento dos dados {e}')