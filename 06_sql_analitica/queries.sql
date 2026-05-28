-- 1. Top 10 paises por emisiones en el ultimo anio disponible
WITH max_year AS (
  SELECT max(CAST(year AS integer)) AS year
  FROM bigdata_p2.emissions_country_year
  WHERE co2 IS NOT NULL
)
SELECT country, CAST(year AS integer) AS year, co2
FROM bigdata_p2.emissions_country_year
WHERE CAST(year AS integer) = (SELECT year FROM max_year)
  AND co2 IS NOT NULL
ORDER BY co2 DESC
LIMIT 10;

-- 2. Top 10 CO2 per capita
WITH max_year AS (
  SELECT max(CAST(year AS integer)) AS year
  FROM bigdata_p2.emissions_country_year
  WHERE co2_per_capita IS NOT NULL
)
SELECT country, CAST(year AS integer) AS year, co2_per_capita, population
FROM bigdata_p2.emissions_country_year
WHERE CAST(year AS integer) = (SELECT year FROM max_year)
  AND co2_per_capita IS NOT NULL
ORDER BY co2_per_capita DESC
LIMIT 10;

-- 3. Variacion de emisiones en America Latina en 10 anios
WITH years AS (
  SELECT max(CAST(year AS integer)) AS y2, max(CAST(year AS integer)) - 10 AS y1
  FROM bigdata_p2.emissions_country_year
)
SELECT
  a.country,
  a.co2 AS co2_inicio,
  b.co2 AS co2_fin,
  b.co2 - a.co2 AS variacion_co2,
  ((b.co2 - a.co2) / nullif(a.co2, 0)) * 100 AS variacion_pct
FROM bigdata_p2.emissions_country_year a
JOIN bigdata_p2.emissions_country_year b ON a.iso_code = b.iso_code
CROSS JOIN years
WHERE CAST(a.year AS integer) = years.y1
  AND CAST(b.year AS integer) = years.y2
  AND b.is_latin_america = 1
  AND a.co2 IS NOT NULL
  AND b.co2 IS NOT NULL
ORDER BY variacion_pct DESC
LIMIT 10;

-- 4. Relacion CO2 per capita y CO2 por PIB del dataset OWID
SELECT
  country,
  CAST(year AS integer) AS year,
  co2_per_capita,
  co2_per_gdp
FROM bigdata_p2.emissions_country_year
WHERE co2_per_capita IS NOT NULL
  AND co2_per_gdp IS NOT NULL
ORDER BY year DESC, co2_per_gdp DESC
LIMIT 10;

-- 5. Intensidad de carbono por energia
SELECT country, CAST(year AS integer) AS year, co2_energy_intensity, primary_energy_consumption, co2
FROM bigdata_p2.emissions_country_year
WHERE co2_energy_intensity IS NOT NULL
ORDER BY year DESC, co2_energy_intensity DESC
LIMIT 10;

-- 6. Emisiones por region
SELECT
  region,
  CAST(year AS integer) AS year,
  sum(co2) AS total_co2
FROM bigdata_p2.emissions_country_year
WHERE co2 IS NOT NULL AND region IS NOT NULL
GROUP BY region, CAST(year AS integer)
ORDER BY year DESC, total_co2 DESC;
