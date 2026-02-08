import pandas as pd
from sqlalchemy import create_engine, text
from datetime import datetime

# Connection string for SQLAlchemy
# format: postgresql://user:password@host:port/dbname
DB_URL = "postgresql://agrimanager:your_secure_password@localhost:5432/crop_yield_db"

def run_etl():
    try:
        # 1. Create SQLAlchemy engine
        engine = create_engine(DB_URL)
        
        # 2. Extract: Pull moisture data from sensor_readings
        # We'll pull data for all time for this demonstration, 
        # but in production, you'd typically filter by date.
        query = """
            SELECT field_id, value, recorded_at 
            FROM sensor_readings 
            WHERE sensor_type = 'moisture'
        """
        df = pd.read_sql(query, engine)
        
        if df.empty:
            print("No moisture data found to process.")
            return

        # 3. Transform: Aggregate and Flag
        # Convert recorded_at to date
        df['report_date'] = pd.to_datetime(df['recorded_at']).dt.date
        
        # Group by field_id and report_date
        summary_df = df.groupby(['field_id', 'report_date']).agg(
            avg_moisture=('value', 'mean')
        ).reset_index()
        
        # Round avg_moisture
        summary_df['avg_moisture'] = summary_df['avg_moisture'].round(2)
        
        # Flag health_status: 'Healthy' if avg_moisture >= 30, else 'Dry'
        summary_df['health_status'] = summary_df['avg_moisture'].apply(
            lambda x: 'Healthy' if x >= 30.0 else 'Dry'
        )
        
        # Add calculated_at timestamp
        summary_df['calculated_at'] = datetime.now()

        # 4. Load: Save to daily_field_health
        # specified if_exists='append' as requested.
        # Note: If there are unique constraint violations (field_id, report_date),
        # this might fail. In a real scenario, you'd use a temporary table and an UPSERT.
        summary_df.to_sql(
            'daily_field_health', 
            engine, 
            if_exists='append', 
            index=False,
            method='multi' # Efficient for bulk inserts
        )
        
        print(f"Successfully processed and loaded {len(summary_df)} rows into daily_field_health.")

    except Exception as e:
        print(f"Error during ETL process: {e}")

if __name__ == "__main__":
    run_etl()
