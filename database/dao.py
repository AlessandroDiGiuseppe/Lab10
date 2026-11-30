from database.DB_connect import DBConnect
from model.filiale import Filiale
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_filiali():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM filiale"
        cursor.execute(query)

        for row in cursor:
            result.append(Filiale(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_collegamenti(threshold):
        """
        Restituisce le coppie di id filiali (f1, f2) e il relativo importo medio
        calcolato su entrambe le direzioni, filtrando per importo medio >= threshold.
        """
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT LEAST(id_filiale_origine, id_filiale_destinazione)    AS f1, 
                       GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2, 
                       AVG(importo) AS importo_medio
                FROM bonifico
                GROUP BY f1, f2
                HAVING importo_medio >= %s
                """
        cursor.execute(query, (threshold,))

        for row in cursor:
            result.append((row["f1"], row["f2"], float(row["importo_medio"])))

        cursor.close()
        conn.close()
        return result