#!/usr/bin/env python
"""Pone el hash del contenido en las URLs de los assets del HTML.

Por que existe: el CDN de Hostinger no cachea el HTML (x-hcdn-cache-status:
DYNAMIC) pero si guarda los .css y .js siete dias en el edge
(Cache-Control: public, max-age=604800). Sin esto, un deploy sirve HTML
nuevo con CSS viejo hasta una semana. Cambiar la URL es lo unico que
ningun cache puede ignorar: no podes servir de cache algo que nunca viste.

Imprime en stdout los archivos que modifico, uno por linea, para que el
hook de pre-commit los vuelva a stagear. Los mensajes van a stderr.
"""
import hashlib
import io
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ('style.css', 'main.js')
DOCUMENTOS = ('index.html',)


def hash_corto(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()[:8]


def main():
    versiones = {}
    for asset in ASSETS:
        ruta = RAIZ / asset
        if ruta.exists():
            versiones[asset] = hash_corto(ruta)

    if not versiones:
        return 0

    tocados = []
    for nombre in DOCUMENTOS:
        ruta = RAIZ / nombre
        if not ruta.exists():
            continue

        # newline='' conserva los CRLF del archivo tal cual estan
        original = io.open(ruta, encoding='utf-8', newline='').read()
        texto = original

        for asset, version in versiones.items():
            # Toma href="style.css" y tambien href="style.css?v=abc12345".
            # Exige comilla justo antes, asi "assets/style.css" no matchea.
            patron = re.compile(
                r'(["\'])' + re.escape(asset) + r'(?:\?v=[0-9a-f]+)?\1'
            )
            reemplazo = r'\g<1>' + asset + '?v=' + version + r'\g<1>'
            texto = patron.sub(reemplazo, texto)

        if texto != original:
            io.open(ruta, 'w', encoding='utf-8', newline='').write(texto)
            tocados.append(nombre)
            sys.stderr.write('cache-bust: ' + nombre + ' -> ' + ', '.join(
                a + '?v=' + v for a, v in sorted(versiones.items())) + '\n')

    for nombre in tocados:
        sys.stdout.write(nombre + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
