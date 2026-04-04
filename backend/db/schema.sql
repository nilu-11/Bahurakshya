BEGIN;

-- Required extensions for UUID generation and spatial support.
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS postgis;

-- River gauge telemetry (DHM / GRDC).
CREATE TABLE IF NOT EXISTS gauge_readings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    station_id VARCHAR NOT NULL,
    recorded_at TIMESTAMPTZ NOT NULL,
    water_level_m DOUBLE PRECISION NOT NULL,
    discharge_m3s DOUBLE PRECISION NULL,
    source VARCHAR NOT NULL CHECK (source IN ('DHM', 'GRDC')),
    CONSTRAINT gauge_readings_station_recorded_unique UNIQUE (station_id, recorded_at)
);

-- Gridded/weather-derived rainfall and soil moisture snapshots.
CREATE TABLE IF NOT EXISTS rainfall_data (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    recorded_at TIMESTAMPTZ NOT NULL,
    latitude DOUBLE PRECISION NOT NULL,
    longitude DOUBLE PRECISION NOT NULL,
    precipitation_mm_hr DOUBLE PRECISION NOT NULL,
    soil_moisture_pct DOUBLE PRECISION NULL,
    source VARCHAR NOT NULL CHECK (source = 'ERA5')
);

-- Historical/real-time landslide event inventory.
CREATE TABLE IF NOT EXISTS landslide_events (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    occurred_at TIMESTAMPTZ NOT NULL,
    location GEOMETRY(Point, 4326) NOT NULL,
    district VARCHAR NOT NULL,
    severity VARCHAR NOT NULL CHECK (severity IN ('minor', 'moderate', 'major', 'catastrophic')),
    deaths INTEGER NULL,
    source VARCHAR NOT NULL
);

-- Sentinel-1 SAR-derived flood extents.
CREATE TABLE IF NOT EXISTS sar_flood_masks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    captured_at TIMESTAMPTZ NOT NULL,
    flood_geometry GEOMETRY(MultiPolygon, 4326) NOT NULL,
    area_km2 DOUBLE PRECISION NOT NULL,
    sentinel_scene_id VARCHAR NOT NULL
);

-- Zone-level multi-source risk scores.
CREATE TABLE IF NOT EXISTS risk_scores (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    scored_at TIMESTAMPTZ NOT NULL,
    zone_id VARCHAR NOT NULL,
    zone_geometry GEOMETRY(Polygon, 4326) NOT NULL,
    lstm_score DOUBLE PRECISION NOT NULL,
    hecras_score DOUBLE PRECISION NOT NULL,
    sar_score DOUBLE PRECISION NOT NULL,
    citizen_score DOUBLE PRECISION NOT NULL,
    composite_score DOUBLE PRECISION NOT NULL,
    risk_level VARCHAR NOT NULL CHECK (risk_level IN ('Safe', 'Watch', 'Warning', 'Evacuate')),
    CONSTRAINT risk_scores_zone_scored_unique UNIQUE (zone_id, scored_at)
);

-- Community-submitted flood reports and ML-assisted validation.
CREATE TABLE IF NOT EXISTS citizen_reports (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    submitted_at TIMESTAMPTZ NOT NULL,
    location GEOMETRY(Point, 4326) NOT NULL,
    photo_url VARCHAR NULL,
    description TEXT NULL,
    flood_detected BOOLEAN NOT NULL,
    trust_score DOUBLE PRECISION NOT NULL CHECK (trust_score >= 0.0 AND trust_score <= 1.0),
    verified BOOLEAN NOT NULL
);

-- Time-series indexes.
CREATE INDEX IF NOT EXISTS idx_gauge_readings_recorded_at
    ON gauge_readings (recorded_at DESC);

CREATE INDEX IF NOT EXISTS idx_gauge_readings_station_id
    ON gauge_readings (station_id);

CREATE INDEX IF NOT EXISTS idx_rainfall_data_recorded_at
    ON rainfall_data (recorded_at DESC);

CREATE INDEX IF NOT EXISTS idx_landslide_events_occurred_at
    ON landslide_events (occurred_at DESC);

CREATE INDEX IF NOT EXISTS idx_sar_flood_masks_captured_at
    ON sar_flood_masks (captured_at DESC);

CREATE INDEX IF NOT EXISTS idx_risk_scores_scored_at
    ON risk_scores (scored_at DESC);

CREATE INDEX IF NOT EXISTS idx_citizen_reports_submitted_at
    ON citizen_reports (submitted_at DESC);

-- Spatial indexes.
CREATE INDEX IF NOT EXISTS idx_landslide_events_location_gist
    ON landslide_events
    USING GIST (location);

CREATE INDEX IF NOT EXISTS idx_sar_flood_masks_geometry_gist
    ON sar_flood_masks
    USING GIST (flood_geometry);

CREATE INDEX IF NOT EXISTS idx_risk_scores_geometry_gist
    ON risk_scores
    USING GIST (zone_geometry);

CREATE INDEX IF NOT EXISTS idx_citizen_reports_location_gist
    ON citizen_reports
    USING GIST (location);

COMMIT;
