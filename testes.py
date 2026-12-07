
import unittest
from pathlib import Path
from html.parser import HTMLParser

PASTA = Path(__file__).parent

class VerificadorHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)


class TestesBarbearia(unittest.TestCase):

    def verificar_pagina(self, arquivo):
        caminho = PASTA / arquivo
        self.assertTrue(caminho.exists())

        conteudo = caminho.read_text(encoding="utf-8")
        parser = VerificadorHTML()
        parser.feed(conteudo)
        parser.close()

        self.assertIn("html", parser.tags)
        self.assertIn("head", parser.tags)
        self.assertIn("body", parser.tags)

        return parser.tags

    def test_pagina_inicial(self):
        self.verificar_pagina("index.html")

    def test_pagina_agendamento(self):
        tags = self.verificar_pagina("agendamento.html")
        self.assertIn("form", tags)

    def test_pagina_confirmacao(self):
        self.verificar_pagina("confirmacao.html")

    def test_arquivo_css(self):
        css = PASTA / "style.css"
        self.assertTrue(css.exists())
        self.assertGreater(css.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
