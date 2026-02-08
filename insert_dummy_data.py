import psycopg2
from psycopg2 import extras
import random
from datetime import datetime, timedelta
import uuid

# Connection parameters from docker-compose.yml
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "user": "agrimanager",
    "password": "your_secure_password",
    "dbname": "crop_yield_db"
}

def get_connection():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None

def ensure_field_exists(cursor):
    """Ensures at least one field exists in field_metadata."""
    cursor.execute("SELECT field_id FROM field_metadata LIMIT 1;")
    field = cursor.fetchone()
    
    if field:
        return field[0]
    
    # Create a dummy field if none exists
    field_id = str(uuid.uuid4())
    cursor.execute(
        """
        INSERT INTO field_metadata (field_id, field_name, location_lat, location_long, crop_type, soil_type, planted_at, total_area_hectares)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING field_id;
        """,
        (field_id, "North Plot", 45.523062, -122.676482, "Corn", "Loam", "2023-05-15", 10.5)
    )
    return cursor.fetchone()[0]

def insert_dummy_sensor_data(num_rows=10):
    conn = get_connection()
    if not conn:
        return

    try:
        with conn.cursor() as cur:
            field_id = ensure_field_exists(cur)
            print(f"Using field_id: {field_id}")

            sensor_types = [
                {"type": "moisture", "unit": "%", "min": 20, "max": 80},
                {"type": "temp", "unit": "C", "min": 15, "max": 35},
                {"type": "ph", "unit": "pH", "min": 5.5, "max": 7.5}
            ]

            data_to_insert = []
            now = datetime.now()

            for i in range(num_rows):
                sensor = random.choice(sensor_types)
                value = round(random.uniform(sensor["min"], sensor["max"]), 2)
                recorded_at = now - timedelta(minutes=i * 15) # Spread readings every 15 mins
                battery_level = round(random.uniform(70, 100), 2)

                data_to_insert.append((
                    field_id,
                    sensor["type"],
                    value,
                    sensor["unit"],
                    recorded_at,
                    battery_level
                ))

            insert_query = """
                INSERT INTO sensor_readings (field_id, sensor_type, value, unit, recorded_at, battery_level)
                VALUES %s
            """
            
            extras.execute_values(cur, insert_query, data_to_insert)
            conn.commit()
            print(f"Successfully inserted {num_rows} rows of dummy sensor data.")

    except Exception as e:
        print(f"Error inserting data: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    insert_dummy_sensor_data(10)
