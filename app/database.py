import pymysql
from app.config import Config

class Database:
    """Database connection manager"""
    
    @staticmethod
    def get_connection():
        """Get database connection"""
        try:
            connection = pymysql.connect(
                host=Config.DB_HOST,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD,
                database=Config.DB_NAME,
                port=Config.DB_PORT,
                charset='utf8mb4',
                cursorclass=pymysql. cursors.DictCursor
            )
            return connection
        except pymysql.Error as e:
            print(f"Database connection error: {e}")
            return None
    
    @staticmethod
    def execute_query(query, args=None, fetch_one=False, fetch_all=False):
        """Execute database query"""
        connection = Database.get_connection()
        if not connection: 
            return None
        
        try: 
            cursor = connection.cursor()
            cursor.execute(query, args or ())
            
            if fetch_one:
                result = cursor.fetchone()
            elif fetch_all:
                result = cursor.fetchall()
            else:
                connection.commit()
                result = cursor.rowcount
            
            cursor.close()
            return result
        except pymysql. Error as e:
            connection.rollback()
            print(f"Query execution error: {e}")
            return None
        finally:
            connection.close()
    
    @staticmethod
    def execute_many(query, args_list):
        """Execute multiple queries"""
        connection = Database.get_connection()
        if not connection: 
            return False
        
        try:
            cursor = connection.cursor()
            for args in args_list: 
                cursor.execute(query, args)
            connection.commit()
            cursor.close()
            return True
        except pymysql.Error as e:
            connection.rollback()
            print(f"Batch query execution error: {e}")
            return False
        finally: 
            connection.close()