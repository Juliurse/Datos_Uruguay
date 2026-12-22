# Datos del Uruguay

Página web hecha con Flask que reúne datos de Uruguay en un solo lugar:
dólar, unidad indexada, sueldo mínimo, inflación, combustibles, supergás,
peajes y clima.

## Qué hace

- Obtiene los datos automáticamente cada vez que se abre la página.
- Combina APIs (JSON) con scraping de páginas web (BeautifulSoup).
- Muestra los precios en una pagina web minimalista con animaciones.

## Demo en vivo

👉 [Ver la página online](https://datos-uruguay.onrender.com/)

> La primera vez que se abre puede tardar cerca de un minuto en cargar,
> porque está en un plan gratuito que apaga el servidor cuando no hay visitas.

## Tecnologías

Python, Flask, requests, BeautifulSoup, HTML y CSS.

## Cómo correrlo

    pip install -r requirements.txt
    python app.py

Después abrí http://127.0.0.1:5000 en el navegador.

## Fuentes de los datos

- [datosUruguay.com](https://datosuruguay.com) (licencia CC BY 4.0)
- Otras fuentes públicas.

## Autor

Julián Urse