-- Schema for Crop Yield Analysis

-- 1. Field Metadata Table
-- Stores static information about the farming plots.
CREATE TABLE IF NOT EXISTS field_metadata (
    field_id UUID PRIMARY KEY DEFAULT gen_random_uuid (),
    field_name VARCHAR(100) NOT NULL,
    location_lat DECIMAL(9, 6),
    location_long DECIMAL(9, 6),
    crop_type VARCHAR(50),
    soil_type VARCHAR(50),
    planted_at DATE,
    total_area_hectares DECIMAL(10, 2),
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

-- 2. Sensor Readings Table
-- Stores high-frequency data from IoT devices.
CREATE TABLE IF NOT EXISTS sensor_readings (
    reading_id BIGSERIAL PRIMARY KEY,
    field_id UUID REFERENCES field_metadata (field_id) ON DELETE CASCADE,
    sensor_type VARCHAR(30) NOT NULL, -- e.g., 'moisture', 'temp', 'ph'
    value DECIMAL(12, 4) NOT NULL,
    unit VARCHAR(10), -- e.g., '%', 'C', 'hPa'
    recorded_at TIMESTAMPTZ NOT NULL,
    battery_level DECIMAL(5, 2), -- monitoring hardware health
    CONSTRAINT fk_field FOREIGN KEY (field_id) REFERENCES field_metadata (field_id)
);

-- 3. Daily Field Health Summary Table
-- Stores aggregated daily metrics for easier reporting.
CREATE TABLE IF NOT EXISTS daily_field_health (
    summary_id SERIAL PRIMARY KEY,
    field_id UUID REFERENCES field_metadata(field_id) ON DELETE CASCADE,
    report_date DATE NOT NULL,
    avg_moisture DECIMAL(5,2),
    health_status VARCHAR(10), -- 'Healthy' or 'Dry'
    calculated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

-- Prevents duplicate entries for the same field/day
UNIQUE (field_id, report_date) );

-- Index for faster time-series queries
CREATE INDEX idx_sensor_readings_time ON sensor_readings (recorded_at DESC);

CREATE INDEX idx_sensor_readings_field ON sensor_readings (field_id);