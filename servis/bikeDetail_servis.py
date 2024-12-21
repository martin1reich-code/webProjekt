from database.database import get_db

class BikeDetail:
    @staticmethod
    def get_bike_by_id(bike_id):
        db = get_db()
        bike = db.execute(
            "SELECT ID_bike, Name, Description, Year, Image, Price FROM Bike WHERE ID_bike = ?",
            (bike_id,)
        ).fetchone()
        if bike is None:
            return "Kolo nenalezeno"
        return bike

    @staticmethod
    def insert_transaction(stratDate, endDate, PaymentMethod, Price, id_user, id_bike):
        db = get_db()

        sql = 'INSERT INTO Rental (StartDate, EndDate, PaymentMethod, Price, ID_user, ID_bike,Status) VALUES (?, ?, ?, ?, ?, ?,?)'
        arguments = [stratDate, endDate, PaymentMethod, Price, id_user, id_bike,"neukončen"]
        db.execute(sql, arguments)
        db.commit()
