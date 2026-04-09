DROP TABLE IF EXISTS road_accidents;

CREATE TABLE road_accidents (
    accident_id INTEGER PRIMARY KEY,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    accident_date TEXT NOT NULL,
    accident_time TEXT NOT NULL,
    hour INTEGER NOT NULL CHECK (hour BETWEEN 0 AND 23),
    day_of_week TEXT NOT NULL,
    is_weekend INTEGER NOT NULL CHECK (is_weekend IN (0, 1)),
    road_type TEXT NOT NULL,
    lanes INTEGER NOT NULL CHECK (lanes > 0),
    traffic_signal INTEGER NOT NULL CHECK (traffic_signal IN (0, 1)),
    weather TEXT NOT NULL,
    visibility TEXT NOT NULL,
    temperature INTEGER NOT NULL,
    traffic_density TEXT NOT NULL,
    cause TEXT NOT NULL,
    accident_severity TEXT NOT NULL,
    vehicles_involved INTEGER NOT NULL CHECK (vehicles_involved >= 0),
    casualties INTEGER NOT NULL CHECK (casualties >= 0),
    is_peak_hour INTEGER NOT NULL CHECK (is_peak_hour IN (0, 1)),
    festival TEXT,
    risk_score REAL NOT NULL CHECK (risk_score BETWEEN 0 AND 1)
);

CREATE INDEX idx_road_accidents_city_state
    ON road_accidents (city, state);

CREATE INDEX idx_road_accidents_date
    ON road_accidents (accident_date);

CREATE INDEX idx_road_accidents_severity
    ON road_accidents (accident_severity);

CREATE INDEX idx_road_accidents_cause
    ON road_accidents (cause);

CREATE INDEX idx_road_accidents_weather
    ON road_accidents (weather);