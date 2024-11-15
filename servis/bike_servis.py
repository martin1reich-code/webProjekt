from database.database import get_db


class Bike:

    @staticmethod
    def get_all(Bike_id = None,):
        db = get_db()

        sql = "SELECT ID_bike, Name, Description, Image FROM Bike "
        arguments = []

        if Bike_id is not None:
            sql += " WHERE ID_bike = ? "
            arguments.append(Bike_id)


        return db.execute(sql, arguments).fetchall()


