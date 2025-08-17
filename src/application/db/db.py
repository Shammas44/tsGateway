import sqlite3

class Db:
    def __init__(self,name:str):
        self.__conn = sqlite3.connect(name)
        self.__cur = self.__conn.cursor()

    def retrieve_equity(self):
        self.__cur.execute('SELECT VALUE FROM EQUITY ORDER BY ID;')
        rows = self.__cur.fetchall()
        return rows

    def close(self):
        self.__conn.close()

