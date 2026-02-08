# Crop Yield Analysis Project

This project simulates a crop yield analysis system using IoT sensor data. It includes a PostgreSQL database setup via Docker, a dummy data generation script, and an ETL process to aggregate sensor readings into daily health summaries.

## Prerequisites

- [Docker](https://www.docker.com/get-started) and [Docker Compose](https://docs.docker.com/compose/install/)
- Python 3.9 or higher
- Required Python packages: `psycopg2-binary`, `pandas`, `sqlalchemy`

## Project Structure

- `docker-compose.yml`: Defines the PostgreSQL database service.
- `scripts/init.sql`: SQL schema for the database.
- `insert_dummy_data.py`: Script to generate and insert 10 rows of dummy sensor readings.
- `etl_process.py`: ETL process using pandas and SQLAlchemy to aggregate moisture readings into daily health summaries.
- `pipeline.py`: Orchestrator script to run the entire data pipeline.

## Getting Started

1. **Start the Database**:
   ```bash
   docker-compose up -d
   ```

2. **Initialize Environment** (Optional):
   The schema is automatically applied on startup via `init.sql`.

3. **Run the Data Pipeline**:
   ```bash
   python3 pipeline.py
   ```
   This will:
   - Insert 10 rows of varied dummy sensor data.
   - Run the ETL process to generate daily field health reports.

## Querying the Database

You can interact with the database using `psql` within the Docker container.

### 1. Interactive Shell
To enter the PostgreSQL interactive terminal:
```bash
docker exec -it crop_analysis_db psql -U agrimanager -d crop_yield_db
```

### 2. Example Queries
You can also run queries directly from your terminal:

**View latest sensor readings**:
```bash
docker exec -it crop_analysis_db psql -U agrimanager -d crop_yield_db -c "SELECT * FROM sensor_readings ORDER BY recorded_at DESC LIMIT 5;"
```

**View daily field health summaries**:
```bash
docker exec -it crop_analysis_db psql -U agrimanager -d crop_yield_db -c "SELECT * FROM daily_field_health;"
```

## Database Schema

### `field_metadata`
Stores static information about farming plots (location, crop type, soil type).

### `sensor_readings`
Stores high-frequency IoT data (moisture, temperature, pH).

### `daily_field_health`
Generated daily summaries.
- **Health Status**: 'Healthy' if average moisture >= 30.0%, otherwise 'Dry'.
