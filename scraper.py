import requests
from bs4 import BeautifulSoup
import re 
from datetime import datetime
from zoneinfo import ZoneInfo

fecha_hoy = datetime.now(ZoneInfo('America/Montevideo')).strftime('%Y-%m-%d')

def obtener_sueldoMinimo():
    url = 'https://datosuruguay.com/sueldo-minimo'
    respuesta = requests.get(url)
    sopa = BeautifulSoup(respuesta.text, 'html.parser')
    texto =  sopa.get_text(" ", strip = True)
    encontrado = re.search(r'Uruguay \d{4}:\s*([\d.,$]+)', texto)
    if encontrado:
        sueldo_Minimo = encontrado.group(1)
    else:
        sueldo_Minimo = 'No encontrado'
    return sueldo_Minimo


def obtener_dolar():
    url = 'https://datosuruguay.com/api/v1/exchange-rates/usd'
    respuesta = requests.get(url, params={'limit': 1}) #limite de lo que devuelve
    datos =  respuesta.json() #la api ya esta en json, hay que recorrer diccionarios
    if datos['data']:  #verificacion de lista no vacia
        dolar_actual = f'${round(datos['data'][0]['value'],2)}' #entramos a la etiqueta data, el primer dicconario (0) y entramos a la etiqueta value que tiene un valor solo
    else:
        dolar_actual = 'No se econcontro'
    
    return dolar_actual

def obtener_combustibles():
    url = 'https://datosuruguay.com/api/v1/fuel-prices'
    respuesta = requests.get(url, params={'limit':3})
    datos = respuesta.json()
    
    for i in range(0,3):  #recorro los tres primeros
        match datos['data'][i]['series']:       #es como un case of en pacal
            case 'gasoil50s':
                gasoil = datos['data'][i]['value']
            case 'premium97':
                premium = datos['data'][i]['value']
            case 'super95':
                super = datos['data'][i]['value']
            
    return { #devuelve los datos como diccionario
            'Gasoil': f'${gasoil}',           #forma de poner el signo de peso en el pasaje
            'Premium': f'${premium}',
            'Super': f'${super}', 
    }

def obtener_peajes():
    url =  'https://datosuruguay.com/api/v1/toll-prices'
    respuesta = requests.get(url, params={'limit':3})
    datos = respuesta.json()
    
    for i in range(0,3):  #recorro los tres primeros
        match datos['data'][i]['series']:       #es como un case of en pacal
            case 'sucive':
                    cobroA = datos['data'][i]['value']
            case 'telepeaje':
                    telepeaje = datos['data'][i]['value']
    return {
        'Cobro_A': f'${cobroA}',
        'Telepeaje': f'${telepeaje}'
    }

def obtener_ui():
    url = 'https://datosuruguay.com/api/v1/indexed-units/ui'
    respuesta = requests.get(url, params={'limit':20})
    datos = respuesta.json()
    
    i = 0
    while (i <= 19) and (datos['data'][i]['date'] != fecha_hoy):
        i = i + 1
    
    ui = f'${round(datos['data'][i]['value'],2)}'
    return ui 

def obtener_supergas():
    url = 'https://datosuruguay.com/api/v1/lpg-prices'
    respuesta = requests.get(url, params={'limit':20})
    datos = respuesta.json()
    
    supergas = f'${datos['data'][0]['value']}'
    return supergas
    
    
def obtener_inflacion():
    url = 'https://datosuruguay.com/api/v1/inflation'
    respuesta = requests.get(url, params={'limit':3})
    datos = respuesta.json()
    
    i = 0
    while (i <= 3) and (datos['data'][i]['series'] != 'annual_12m_total_country'):
        i = i + 1
    
    inflacion = f'%{round(datos['data'][i]['value'], 2)}'
    
    return inflacion
    
def obtener_clima():
    
    url = 'https://aviationweather.gov/api/data/metar'   #api de clima en aereopuertos
    respuesta = requests.get(url,
                            params={"ids": "SUMU", "format": "json"},  #datos qu ele doy para qu eme devuleva lo que quiera
                            headers={"User-Agent": "mi-proyecto-estudiante"},  #para que me permita entrar y ver que no soy robot
                            timeout=10,
                            )  #esta documentacion se puede ver en la web de la api
    respuesta.raise_for_status()  #revisa si salio bien 
    datos = respuesta.json()
    temperatura = f'{datos[0]['temp']}°C'
    
    url2 = 'https://www.inumet.gub.uy/'
    respuesta2 = requests.get(url2)
    sopa2 = BeautifulSoup(respuesta2.text, 'html.parser')
    estado_clima = sopa2.find('span', id='pron_desc_0_1')
    
    return {
        'temeperatura': temperatura,
        'estado_clima': estado_clima.text,
    }

