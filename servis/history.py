from database.database import get_db


class History:

    @staticmethod
    def get_money():
        db = get_db()

        sql = "SELECT Price FROM Rental "
        arguments = []



        return db.execute(sql, arguments).fetchall()

    @staticmethod
    def most_rented_bike():
        db = get_db()

        sql = """
        SELECT 
            Rental.ID_bike, 
            Bike.Name, 
            Bike.Description, 
            Bike.Image, 
            COUNT(Rental.ID_bike) AS RentalCount
        FROM Rental
        JOIN Bike ON Rental.ID_bike = Bike.ID_bike
        GROUP BY Rental.ID_bike
        ORDER BY RentalCount DESC
        LIMIT 1
        """
        return db.execute(sql).fetchone()

    @staticmethod
    def most_rented_bikes():
        db = get_db()

        sql = """
            SELECT 
                Rental.ID_bike, 
                Bike.Name, 
                Bike.Description, 
                Bike.Image, 
                COUNT(Rental.ID_bike) AS RentalCount
            FROM Rental
            JOIN Bike ON Rental.ID_bike = Bike.ID_bike
            GROUP BY Rental.ID_bike
            ORDER BY RentalCount DESC
            
            """
        return db.execute(sql).fetchall()


    @staticmethod
    def rented_bikes():
        db = get_db()

        sql = """
                SELECT 
                    ID_rental, StartDate,EndDate,PaymentMethod,Price,ID_user,ID_bike,Status
                FROM Rental
                
    
                """
        return db.execute(sql).fetchall()