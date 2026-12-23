-- Warehouse: the compute that runs queries (smallest size, pauses when idle)
CREATE WAREHOUSE IF NOT EXISTS COMPUTE_WH
  WAREHOUSE_SIZE = 'XSMALL' AUTO_SUSPEND = 60 AUTO_RESUME = TRUE;

-- Database and table that store the weather readings
CREATE DATABASE IF NOT EXISTS weather_db;
USE DATABASE weather_db;
USE SCHEMA public;

CREATE TABLE IF NOT EXISTS weather (
    city STRING,
    temp FLOAT,
    report_time TIMESTAMP
);

-- View without duplicate readings
CREATE OR REPLACE VIEW weather_clean AS
SELECT DISTINCT city, temp, report_time
FROM weather;

-- User for the pipeline, using key-pair login.
-- Replace the placeholder with the PUBLIC key printed by make_key.py.
-- Never put the private key (rsa_key.p8) anywhere in the repository.
CREATE USER IF NOT EXISTS PIPELINE_USER;
ALTER USER PIPELINE_USER SET DEFAULT_WAREHOUSE = COMPUTE_WH;
ALTER USER PIPELINE_USER SET RSA_PUBLIC_KEY = '<your_public_key>';
