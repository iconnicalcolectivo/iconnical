import os

BASE_DIR = "iconnical"

DIRS = [
    ".github/workflows",
    "acervo-2015-2017/pdf-historicos",
    "acervo-2015-2017/indices-tematicos",
    "datos-y-fuentes/matrices-indicadores",
    "datos-y-fuentes/referencias-bibliograficas",
    "memorias-chats/condensados",
    "informes/ediciones-semanales",
    "informes/dossiers-territoriales",
    "pauta-y-alianzas/fichas-patrocinio",
    "scripts",
    "assets/css",
    "assets/img/emblema-iconnical",
    "assets/img/mapas-y-graficos",
    "assets/img/pauta",
    "assets/js",
]

FILES = {
    "README.md": "# Colectivo Iconnical — Semanario Técnico y Arraigo Cultural\n",
    "index.html": "<!DOCTYPE html>\n<html lang=\"es\">\n<head>\n  <meta charset=\"UTF-8\">\n  <title>Colectivo Iconnical</title>\n</head>\n<body>\n  <h1>Colectivo Iconnical</h1>\n</body>\n</html>\n",
    "robots.txt": "User-agent: *\nAllow: /\n",
    "rss.xml": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<rss version=\"2.0\"><channel><title>Colectivo Iconnical</title></channel></rss>\n",
    "sitemap.xml": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\"></urlset>\n",
    ".github/workflows/validar-edicion.yml": "name: Validar edicion\non: [push]\njobs:\n  check:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n",
    "datos-y-fuentes/bitacora-verificacion.md": "# Bitacora de verificacion de datos y fuentes\n",
    "pauta-y-alianzas/lineamientos-eticos.md": "# Lineamientos de pauta editorial y separacion con notas tecnicas\n",
    "scripts/generar_indice_ediciones.py": "#!/usr/bin/env python3\n# Genera o actualiza indices locales del repositorio\n",
    "scripts/verificar_enlaces.py": "#!/usr/bin/env python3\n# Verifica rutas y enlaces del proyecto\n",
    "assets/css/informe-onu-sierra.css": "/* Estilo base tipo informe tecnico y arraigo cultural */\n",
    "assets/css/captura-portada.css": "/* Reglas para encuadre limpio de captura de pantalla */\n",
    "assets/js/lector-edicion.js": "// Interacciones ligeras de lectura\n",
}


def crear_arbol(base_dir: str) -> None:
    os.makedirs(base_dir, exist_ok=True)

    for rel_dir in DIRS:
        full_dir = os.path.join(base_dir, rel_dir)
        os.makedirs(full_dir, exist_ok=True)
        keep_file = os.path.join(full_dir, ".gitkeep")
        if not os.listdir(full_dir):
            with open(keep_file, "w", encoding="utf-8") as f:
                f.write("")

    for rel_file, content in FILES.items():
        full_file = os.path.join(base_dir, rel_file)
        os.makedirs(os.path.dirname(full_file), exist_ok=True)
        with open(full_file, "w", encoding="utf-8") as f:
            f.write(content)

    print(f"Estructura creada en: {os.path.abspath(base_dir)}")


if __name__ == "__main__":
    crear_arbol(BASE_DIR)
