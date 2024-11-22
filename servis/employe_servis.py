from database.database import get_db

class Employe:
    @staticmethod
    def insert_maintance( Description,State, date,ID_servis):
        db = get_db()

        sql = 'INSERT INTO Maintenance ( Description,State, Date,ID_servis) VALUES ( ?,?, ?, ?)'
        arguments = [ Description,State, date,ID_servis]
        db.execute(sql, arguments)
        db.commit()

    @staticmethod
    def insert_servi_reques(ProblemDescription, RequestDate,ID_bike):
        db = get_db()

        sql = 'INSERT INTO Servis_Request (ProblemDescription, RequestDate, ID_bike) VALUES ( ?, ?, ?)'
        arguments = [ProblemDescription, RequestDate, ID_bike]
        db.execute(sql, arguments)
        db.commit()