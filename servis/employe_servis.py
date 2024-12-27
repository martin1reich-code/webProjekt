from database.database import get_db
from servis.history import History


class Employe:
    @staticmethod
    def insert_maintance( Description,date,ID_servis):
        db = get_db()

        sql = 'INSERT INTO Maintenance ( Description,State, Date,ID_servis) VALUES ( ?,?, ?, ?)'
        arguments = [ Description,'dokonceno', date,ID_servis]
        db.execute(sql, arguments)
        db.commit()

    @staticmethod
    def insert_servi_reques(ProblemDescription, RequestDate,ID_bike):
        db = get_db()

        sql = 'INSERT INTO Servis_Request (ProblemDescription, RequestDate, ID_bike,State) VALUES ( ?, ?, ?, ?)'
        arguments = [ProblemDescription, RequestDate, ID_bike,"čekajíci"]
        db.execute(sql, arguments)
        db.commit()

    @staticmethod
    def get_all( ):
        db = get_db()

        sql = "SELECT ID_servis, ProblemDescription, RequestDate, ID_bike, State FROM Servis_Request "
        arguments = []

        return db.execute(sql, arguments).fetchall()

    @staticmethod
    def insert_New_bike(Name,Year,Description,Status,Image,Price):
        db = get_db()

        sql = 'INSERT INTO Bike (Name,Year,Description,Status,Image,Price) VALUES ( ?, ?, ?, ?, ?, ?)'
        arguments = [Name,Year,Description,Status,Image,Price]
        db.execute(sql, arguments)
        db.commit()


    @staticmethod
    def get_rentals(month_from, month_to):
        db = get_db()

        # Pokud nejsou zadány konkrétní měsíce, vrátíme všechny záznamy
        if month_from == "0" and month_to == "0":
            sql = """
            SELECT * 
            FROM Rental
            """
            rows = db.execute(sql).fetchall()
            return [dict(row) for row in rows]

        # Získání rozsahu měsíců (například od 3 do 6)
        month_from = int(month_from)
        month_to = int(month_to)

        # Pokud je pouze jeden měsíc
        if month_from == month_to:
            sql = """
            SELECT * 
            FROM Rental
            WHERE strftime('%m', StartDate) = ?
            """
            rows = db.execute(sql, (f"{month_from:02}",)).fetchall()
            return [dict(row) for row in rows]

        # Pokud je rozsah měsíců
        sql = """
        SELECT * 
        FROM Rental
        WHERE strftime('%m', StartDate) BETWEEN ? AND ?
        """
        rows = db.execute(sql, (f"{month_from:02}", f"{month_to:02}")).fetchall()
        return [dict(row) for row in rows]


    @staticmethod
    def test_rentals(start_date, end_date):
        db = get_db()

        # SQL dotaz pro hledání půjček v daném časovém rozmezí
        sql = """
        SELECT * 
        FROM Rental
        WHERE (
            (StartDate BETWEEN ? AND ?) OR
            (EndDate BETWEEN ? AND ?) OR
            (StartDate <= ? AND EndDate >= ?)
        )
        """

        # Spuštění SQL dotazu s parametry: start_date, end_date
        rows = db.execute(sql, (start_date, end_date, start_date, end_date, start_date, end_date)).fetchall()

        # Převedení každého řádku na slovník a vrácení výsledků
        return [dict(row) for row in rows]

    @staticmethod
    def update_rental_status_to_completed(rental_id):
        try:
            db = get_db()

            sql = 'UPDATE Rental SET Status = ? WHERE ID_rental = ?'
            arguments = ["ukončen", rental_id]
            db.execute(sql, arguments)
            db.commit()

            return "Status updated to completed."

        except Exception as e:

            print(f"Error updating rental status: {e}")

            return "Error updating status"

    @staticmethod
    def update_servis_request_state(ID_servis):
        db = get_db()

        sql = 'UPDATE Servis_Request SET State = ? WHERE ID_servis = ?'
        arguments = ["dokončeno", ID_servis]
        db.execute(sql, arguments)
        db.commit()