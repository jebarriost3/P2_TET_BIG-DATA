# Punto 8 - Visualizacion y aplicacion Streamlit

## Descripcion

En este punto se construye una aplicacion de visualizacion de datos con Streamlit.

La aplicacion permite explorar metricas de emisiones de CO2, poblacion y consumo de energia por pais y por anio.

## Archivo usado

```text
08_visualizacion_api/streamlit_app.py
```

## Fuente usada por la aplicacion

La aplicacion se desplego en una instancia EC2 y usa el archivo:

```text
/home/ec2-user/data/owid-co2-data.csv
```

## Ejecucion en EC2

```bash
nohup ~/.local/bin/streamlit run streamlit_app.py \
  --server.address 0.0.0.0 \
  --server.port 8501 \
  > streamlit.log 2>&1 &
```

## Visualizaciones incluidas

- Indicadores generales por año.
- Top 20 paises segun la metrica seleccionada.
- Grafico de dispersion entre poblacion y CO2 per capita.
- Tabla con los paises principales segun la metrica seleccionada.

## Extracto de codigo

```python
fig_bar = px.bar(
    top,
    x=metric,
    y="country",
    orientation="h",
    title=f"Top 20 paises por {metric}",
)
st.plotly_chart(fig_bar, use_container_width=True)
```

Este fragmento genera una visualizacion interactiva con Plotly dentro de Streamlit.

## API Gateway

Se creo un HTTP API Gateway apuntando a la aplicacion Streamlit desplegada en EC2.

Endpoint:

```text
https://old129kja3.execute-api.us-east-1.amazonaws.com
```

## Verificacion

```bash
curl -I https://old129kja3.execute-api.us-east-1.amazonaws.com
```

Resultado esperado:

```text
HTTP/2 200
server: TornadoServer/6.5.5
```

## Evidencias

- Pantallazo del dashboard Streamlit funcionando.
![alt text](image.png)
- Pantallazo del grafico de dispersion poblacion vs CO2 per capita.
![alt text](image-1.png)
- Pantallazo de la tabla de resultados.
![alt text](image-2.png)