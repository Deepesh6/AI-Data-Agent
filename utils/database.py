import psycopg2

class DatabaseUtil:
    def __init__(self, db_config):
        self.db_config = db_config
        try:
            self.connection = psycopg2.connect(**db_config)
        except Exception as e:
            print(f"Error connecting to PostgreSQL: {e}")
            self.connection = None


    # somthig that will find the context from the database that can be used by the llm

    def schema_details(self, schema_name):

        try: 
            schema_info_context = ""
            connection = self.connection
            cursor = connection.cursor()

            schema_info_context = f"Database Schema: {schema_name}\n"

            cursor.execute("Select table_name from information_schema.tables where table_schema = %s;", (schema_name,))
            table_list = cursor.fetchall()

            for table in table_list:
                table_name = table[0]
                schema_info_context = f"{schema_info_context}\nTable: {table_name}\n"

                cursor.execute("SELECT column_name, data_type FROM information_schema.columns WHERE table_schema = %s AND table_name = %s;", (schema_name, table_name))
                column_list = cursor.fetchall()

                for column in column_list:
                    column_name = column[0]
                    data_type = column[1]
                    schema_info_context = f"{schema_info_context}  Column: {column_name}, Data Type: {data_type}\n"


                cursor.execute(f"Select * from {schema_name}.{table_name} limit 5;")
                sample_data = cursor.fetchall()
                schema_info_context = f"{schema_info_context}  Sample Data: \n"
                for row in sample_data:
                    schema_info_context = f"{schema_info_context}    Row: {row}\n"
               
        except Exception as e:
            print(f"Error retrieving schema details: {e}")
            schema_info_context = f"Error retrieving schema details: {e}"   

        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

        return schema_info_context


    def execute_sql(self, query):
        try:
            connection = self.connection
            cursor = connection.cursor()
            cursor.execute(query)
            result = cursor.fetchall()
            connection.commit()
            return str(result)
        except Exception as e:
            print(f"Error executing query: {e}")
            return None
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

     
obj = DatabaseUtil({"host": "localhost",
                    "port": 5432,
                    "user": "postgres",
                    "password": "admin123",
                    "dbname": "postgres"})

results = obj.schema_details("public")

with open("test_schmea.txt", "w") as f:
    f.write(results)
