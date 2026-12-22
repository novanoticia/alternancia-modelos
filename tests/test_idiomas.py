"""Comprueba que las traducciones siguen al original y se distribuyen con el skill."""

import hashlib
from pathlib import Path
import re
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build import build
from validate import NAME, PLUGIN

SKILL = ROOT / PLUGIN / "skills" / NAME
FUENTES = [SKILL / "SKILL.md", SKILL / "references/contrato.md", SKILL / "references/registro.md"]
I18N = SKILL / "references/i18n"
IDIOMAS = ("en", "fr")


def leer(ruta):
    return ruta.read_text(encoding="utf-8")


def filas(idioma):
    """Devuelve [(ID, texto en español, traducción)] de la tabla de un idioma."""
    return re.findall(r"^\| `(\w+)` \| (.+?) \| (.+?) \|$", leer(I18N / f"{idioma}.md"), re.M)


class IdiomasTests(unittest.TestCase):
    def test_hay_un_fichero_por_idioma_declarado(self):
        self.assertEqual({p.stem for p in I18N.glob("*.md")}, set(IDIOMAS))
        self.assertEqual(re.findall(r"^<!-- i18n:(inicio|fin) -->$", leer(FUENTES[0]), re.M), ["inicio", "fin"])
        bloque = leer(FUENTES[0]).split("<!-- i18n:inicio -->")[1].split("<!-- i18n:fin -->")[0]
        for idioma in IDIOMAS:
            self.assertIn(f"(references/i18n/{idioma}.md)", bloque)
            self.assertIn(f"`idioma={idioma}`", leer(ROOT / "README.md"))

    def test_las_traducciones_estan_al_dia(self):
        huella = hashlib.sha256(b"".join(f.read_bytes() for f in FUENTES)).hexdigest()[:12]
        for idioma in IDIOMAS:
            with self.subTest(idioma):
                self.assertIn(f" idioma={idioma} ", leer(I18N / f"{idioma}.md").splitlines()[0])
                self.assertIn(f"fuente-sha256={huella} ", leer(I18N / f"{idioma}.md").splitlines()[0],
                              f"revisa la traducción y pon fuente-sha256={huella}")

    def test_mismos_textos_y_originales_literales(self):
        original = re.sub(r"<!-- i18n:inicio -->.*?<!-- i18n:fin -->", "",
                          "\n".join(leer(f) for f in FUENTES), flags=re.S)
        referencia = [(clave, es) for clave, es, _ in filas(IDIOMAS[0])]
        self.assertEqual(len(dict(referencia)), len(referencia))
        for idioma in IDIOMAS:
            self.assertEqual([(clave, es) for clave, es, _ in filas(idioma)], referencia)
        for clave, es in referencia:
            with self.subTest(clave):
                self.assertIn(es, original)

    def test_no_falta_ningun_texto_del_contrato_ni_del_registro(self):
        textos = {es for _, es, _ in filas(IDIOMAS[0])}
        contrato, registro = leer(FUENTES[1]), leer(FUENTES[2])
        campos = re.findall(r"^[A-ZÁÉÍÓÚÑ]{4}.*:$", contrato, re.M)
        columnas = re.search(r"^\| (Subtarea .*) \|$", registro, re.M)[1].split(" | ")
        notas = re.findall(r"^- «(.+)»$", registro, re.M)
        self.assertEqual((len(campos), len(columnas), len(notas)), (7, 7, 4))
        self.assertEqual(set(campos + columnas + notas) - textos, set())

    def test_los_dos_paquetes_incluyen_las_traducciones(self):
        with tempfile.TemporaryDirectory() as salida:
            for paquete in build(ROOT, salida):
                with zipfile.ZipFile(paquete) as archivo:
                    for idioma in IDIOMAS:
                        self.assertTrue(any(n.endswith(f"/references/i18n/{idioma}.md")
                                            for n in archivo.namelist()), paquete.name)


if __name__ == "__main__":
    unittest.main()
