import sqlite3 as conector

conexao = conector.connect("./meu_banco.db")
cursor = conexao.cursor()

try:
    comando = ''' CREATE TABLE Marca (
              id INTEGER NOT NULL,
              nome TEXT NOT NULL,
              sigla CHARACTER(2) NOT NULL,
              PRIMARY KEY (id)
              );'''

    cursor.execute(comando)
    conexao.commit()
except conector.DatabaseError as err:
    print("Erro de banco de dados", err)

finally:
    if conexao:
        cursor.close()
        conexao.close()
import sqlite3 as conector

conexao = conector.connect("./meu_banco.db")
cursor = conexao.cursor()
