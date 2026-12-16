"""Serveur local qui se comporte comme Vercel (adresses propres + page 404).

Usage : python3 tools/serveur.py [port]   (8250 par défaut), depuis n'importe où.
  http://localhost:8250/            → index.html (site publié)
  http://localhost:8250/en/reserver → en/reserver.html
  http://localhost:8250/etapes/propositions/agence.html → pages de travail (non publiées)
"""
import http.server
import os
import pathlib
import sys

RACINE = pathlib.Path(__file__).resolve().parent.parent


class Gestion(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(RACINE), **k)

    def send_head(self):
        chemin = self.path.split('?', 1)[0].split('#', 1)[0]
        local = RACINE / chemin.lstrip('/')
        if local.is_dir() and not chemin.endswith('/') and (local / 'index.html').is_file():
            self.path = chemin + '/index.html' + self.path[len(chemin):]
        elif chemin != '/' and not local.exists() and (local.parent / (local.name + '.html')).is_file():
            self.path = chemin + '.html' + self.path[len(chemin):]
        elif not local.exists() and not (local.parent / (local.name + '.html')).exists():
            self.send_response(404)
            corps = (RACINE / '404.html').read_bytes()
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)
            return None
        return super().send_head()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8250
    print(f'http://localhost:{port}/')
    http.server.ThreadingHTTPServer(('', port), Gestion).serve_forever()
