USE DATABASE weather_db;
USE SCHEMA public;

-- 1. Latest reading for each city
SELECT city, temp, report_time
FROM weather_clean
QUALIFY ROW_NUMBER() OVER (PARTITION BY city ORDER BY report_time DESC) = 1;

-- 2. Cities ranked by average temperature (hottest first)
SELECT city, ROUND(AVG(temp), 1) AS avg_temp
FROM weather_clean
GROUP BY city
ORDER BY avg_temp DESC;

-- 3. Minimum and maximum temperature per city
SELECT city, MIN(temp) AS min_temp, MAX(temp) AS max_temp
FROM weather_clean
GROUP BY city;

-- 4. Temperature change since the previous reading
SELECT city, report_time, temp,
       temp - LAG(temp) OVER (PARTITION BY city ORDER BY report_time) AS change
FROM weather_clean
ORDER BY city, report_time;

-- 5. Readings in Indian time (the data is stored in UTC)
SELECT city, temp,
       CONVERT_TIMEZONE('UTC', 'Asia/Kolkata', report_time) AS india_time
FROM weather_clean
ORDER BY india_time DESC;

-- 6. Cities above 20 degrees in the latest reading
SELECT city, temp
FROM weather_clean
QUALIFY ROW_NUMBER() OVER (PARTITION BY city ORDER BY report_time DESC) = 1
   AND temp > 20;
