import sqlite3 as conector

conexao = conector.connect("./meu_banco.db")
cursor = conexao.cursor()

try:
    comando = ''' CREATE TABLE Pessoa (
              cpf INTEGER NOT NULL,
              nome TEXT NOT NULL,
              nascimento DATE NOT NULL,
              oculos BOOLEAN NOT NULL,
              PRIMARY KEY (cpf)
              );'''

    cursor.execute(comando)
    conexao.commit()
    
except conector.DatabaseError as err:
    print("Erro de banco de dados", err)

finally:
    if conexao:
        cursor.close()
        conexao.close()
