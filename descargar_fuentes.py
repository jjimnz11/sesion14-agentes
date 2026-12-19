"""Guardo extractos de documentación oficial para repetir la investigación."""
import json
from datetime import datetime, timezone
import requests
from bs4 import BeautifulSoup
from comun import ROOT

FUENTES = [
    ('Listas en Python 3.12', 'https://docs.python.org/3.12/tutorial/introduction.html', 'lists'),
    ('Tuplas y secuencias en Python 3.12', 'https://docs.python.org/3.12/tutorial/datastructures.html', 'tuples-and-sequences'),
]

def main():
    documentos = []
    for i, (titulo, url, seccion) in enumerate(FUENTES, 1):
        respuesta = requests.get(url, timeout=30)
        respuesta.raise_for_status()
        nodo = BeautifulSoup(respuesta.text, 'html.parser').find(id=seccion)
        if nodo is None:
            raise ValueError(f'No encuentro la sección {seccion}')
        texto = nodo.get_text(' ', strip=True)
        documentos.append({'id': i, 'titulo': titulo, 'url': url + '#' + seccion,
            'fecha_descarga_utc': datetime.now(timezone.utc).isoformat(), 'texto': texto})
    (ROOT / 'datos').mkdir(exist_ok=True)
    (ROOT / 'datos/fuentes.json').write_text(json.dumps(documentos, ensure_ascii=False, indent=2))
    print('He descargado dos secciones de la documentación oficial.')

if __name__ == '__main__':
    main()
