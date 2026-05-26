import os
import pandas as pd
from sqlalchemy import create_engine, inspect

# ==============================================================================

M_USER = "root"  
M_PASSWORD = "root"  
M_HOST = "localhost" 
M_PORT = "3306"  
M_DATABASE = "cinetracker"  


SQLITE_FILE_NAME = "banco_convertido.db"
# ==============================================================================


def mysql_to_sqlite():
    print("🔄 Iniciando o processo de conversão...")

    mysql_url = f"mysql+pymysql://{M_USER}:{M_PASSWORD}@{M_HOST}:{M_PORT}/{M_DATABASE}"
    try:
        mysql_engine = create_engine(mysql_url)

        with mysql_engine.connect() as conn:
            print("✅ Conexão com o MySQL realizada com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao conectar no MySQL: {e}")
        return

    sqlite_url = f"sqlite:///{SQLITE_FILE_NAME}"
    if os.path.exists(SQLITE_FILE_NAME):
        print(f"⚠️ O arquivo '{SQLITE_FILE_NAME}' já existe. Ele será atualizado.")

    sqlite_engine = create_engine(sqlite_url)

    inspector = inspect(mysql_engine)
    tabelas = inspector.get_table_names()

    if not tabelas:
        print("❌ Nenhuma tabela encontrada neste banco de dados MySQL.")
        return

    print(f"📋 Encontrada(s) {len(tabelas)} tabela(s) para exportar.")

    for i, tabela in enumerate(tabelas, 1):
        print(f"⏳ [{i}/{len(tabelas)}] Convertendo tabela: {tabela}...", end="")

        try:

            df = pd.read_sql_table(tabela, con=mysql_engine)

            df.to_sql(
                tabela, con=sqlite_engine, index=False, if_exists="replace"
            )
            print(" Pronto! 🎉")
        except Exception as e:
            print(f" Erro ao processar esta tabela: {e} ❌")

    print("\n==============================================================================")
    print(f"🏆 Processo concluído! Seu arquivo está pronto em: {os.path.abspath(SQLITE_FILE_NAME)}")
    print("==============================================================================")


if __name__ == "__main__":
    mysql_to_sqlite()