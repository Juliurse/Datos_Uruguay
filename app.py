from flask import Flask, render_template
from scraper import obtener_sueldoMinimo, obtener_dolar, obtener_combustibles, obtener_peajes, obtener_ui, obtener_supergas, obtener_inflacion, obtener_clima
from datetime import datetime
from zoneinfo import ZoneInfo

# PAGINA WEB
app = Flask(__name__)  
@app.route("/")
def inicio():
    datos = {
        'fecha_hoy': datetime.now(ZoneInfo('America/Montevideo')).strftime('%d/%m/%Y'),
        'sueldoMin': obtener_sueldoMinimo(),
        'dolar':  obtener_dolar(),
        'combustibles': obtener_combustibles(),
        'peajes': obtener_peajes(),
        'ui': obtener_ui(),
        'supergas': obtener_supergas(),
        'inflacion': obtener_inflacion(),
        'clima': obtener_clima()
    }
    
    return render_template('inicio.html', datos = datos)   

if __name__ == "__main__": 
    app.run(debug=True)