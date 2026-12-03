
-- WEATHER ETL PIPELINE BUSINESS QUERIES

-- 1. Total weather records
SELECT COUNT(*) AS total_records
FROM public.weather_data;

-- 2. Average temperature
SELECT ROUND(AVG(temperature)::numeric, 2) AS average_temperature
FROM public.weather_data;

-- 3. Highest temperature
SELECT MAX(temperature) AS highest_temperature
FROM public.weather_data;

-- 4. Lowest temperature
SELECT MIN(temperature) AS lowest_temperature
FROM public.weather_data;

-- 5. Average humidity
SELECT ROUND(AVG(humidity)::numeric, 2) AS average_humidity
FROM public.weather_data;

-- 6. Total rainfall
SELECT ROUND(SUM(rainfall)::numeric, 2) AS total_rainfall
FROM public.weather_data;

-- 7. Average wind speed
SELECT ROUND(AVG(wind_speed)::numeric, 2) AS average_wind_speed
FROM public.weather_data;

-- 8. Average temperature by city
SELECT city, ROUND(AVG(temperature)::numeric, 2) AS average_temperature
FROM public.weather_data
GROUP BY city
ORDER BY average_temperature DESC;

-- 9. Average rainfall by city
SELECT city, ROUND(AVG(rainfall)::numeric, 2) AS average_rainfall
FROM public.weather_data
GROUP BY city
ORDER BY average_rainfall DESC;

-- 10. Average humidity by city
SELECT city, ROUND(AVG(humidity)::numeric, 2) AS average_humidity
FROM public.weather_data
GROUP BY city
ORDER BY average_humidity DESC;

-- 11. Top 5 hottest records
SELECT city, date, temperature
FROM public.weather_data
ORDER BY temperature DESC
LIMIT 5;

-- 12. Temperature ranking by city
SELECT city,
ROUND(AVG(temperature)::numeric, 2) AS average_temperature,
RANK() OVER (ORDER BY AVG(temperature) DESC) AS temperature_rank
FROM public.weather_data
GROUP BY city;

-- 13. Daily weather trends
SELECT date,
ROUND(AVG(temperature)::numeric, 2) AS daily_average_temperature,
ROUND(AVG(humidity)::numeric, 2) AS daily_average_humidity
FROM public.weather_data
GROUP BY date
ORDER BY date;

-- 14. Total records by city
SELECT city, COUNT(*) AS total_records
FROM public.weather_data
GROUP BY city
ORDER BY total_records DESC;
