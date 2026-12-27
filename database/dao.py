from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_artist(ruolo):
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT A.artist_id, A.name, count(AU.object_id) as totali
                    FROM artists A, authorship AU, objects O
                    WHERE A.artist_id = AU.artist_id AND AU.object_id = O.object_id
                    AND O.curator_approved = 1
                    AND AU.role = %s
                    GROUP BY A.artist_id, A.name
                    """
        try:
            cursor.execute(query, (ruolo,))

            for row in cursor:
                artista = Artist(
                    artist_id=row["artist_id"],
                    name=row["name"],
                    num_objects=row["totali"],
                )
                result.append(artista)

        except Exception as e:
                print(f"Errore query metodo_modello: {e}")
                result = None

        finally:
            cursor.close()
            conn.close()
        return result


    @staticmethod
    def get_role():
        conn = DBConnect.get_connection()
        if conn is None:
            print("Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT DISTINCT A.role
                    FROM authorship A
                    """
        try:
            cursor.execute(query)

            for row in cursor:
                result.append(row["role"])     # Anche con valori unici aggiungi sempre un dizionario

        except Exception as e:
                print(f"Errore query metodo_modello: {e}")
                result = None

        finally:
            cursor.close()
            conn.close()
        return result

