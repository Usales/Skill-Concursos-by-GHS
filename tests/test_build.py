"""Testes do build.py e da integridade da skill. Rodar: python -m unittest discover -s tests -v"""
import sys
import unittest
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
import build  # noqa: E402


class TestSkill(unittest.TestCase):
    def test_skill_valida(self):
        self.assertEqual(build.validar(), [])

    def test_frontmatter(self):
        fm, _ = build.separar_frontmatter(build.ler_texto(build.PASTA / "SKILL.md"))
        desc = build.campo_frontmatter(fm, "description")
        self.assertLessEqual(len(desc), build.LIMITE_DESCRICAO)
        self.assertEqual(build.campo_frontmatter(fm, "name"), "estudo-concursos")
        self.assertRegex(build.versao_da_skill(fm), r"^\d+\.\d+")

    def test_description_tem_o_que_faz_e_quando_usar(self):
        fm, _ = build.separar_frontmatter(build.ler_texto(build.PASTA / "SKILL.md"))
        desc = build.campo_frontmatter(fm, "description").lower()
        for gatilho in ("edital", "banca", "o que mais cai", "provas anteriores"):
            self.assertIn(gatilho, desc)

    def test_skill_md_nao_passa_do_limite(self):
        n = build.ler_texto(build.PASTA / "SKILL.md").count("\n") + 1
        self.assertLessEqual(n, build.LIMITE_LINHAS_SKILL)

    def test_compatibilidade_nao_promete_o_que_nao_verificamos(self):
        fm, _ = build.separar_frontmatter(build.ler_texto(build.PASTA / "SKILL.md"))
        comp = build.campo_frontmatter(fm, "compatibility").lower()
        for nome in ("muse", "chatgpt", "gemini"):
            self.assertNotIn(nome, comp, f"compatibility cita {nome} sem verificação (README diz que precisa do prompt único)")


class TestBuild(unittest.TestCase):
    def test_zip_sem_barra_invertida_e_com_pasta_raiz(self):
        z = zipfile.ZipFile(__import__("io").BytesIO(build.montar_zip()))
        nomes = z.namelist()
        self.assertTrue(nomes)
        self.assertFalse(any("\\" in n for n in nomes), "nome com barra invertida quebra a instalação")
        self.assertTrue(all(n.startswith("estudo-concursos/") for n in nomes))
        self.assertIn("estudo-concursos/SKILL.md", nomes)

    def test_zip_igual_a_pasta(self):
        z = zipfile.ZipFile(__import__("io").BytesIO(build.montar_zip()))
        for caminho in build.arquivos_da_skill():
            nome = caminho.relative_to(build.RAIZ).as_posix()
            self.assertEqual(z.read(nome), build.ler_texto(caminho).encode("utf-8"), nome)

    def test_zip_reproduzivel(self):
        self.assertEqual(build.montar_zip(), build.montar_zip())

    def test_prompt_unico_contem_tudo(self):
        texto = build.montar_prompt(nucleo=False)
        for _, rel, _, _ in build.ANEXOS:
            for l in build.ler_texto(build.PASTA / rel).splitlines():
                if l.strip():
                    self.assertIn(l.strip(), texto, f"{rel}: linha ausente no prompt único")

    def test_prompt_nucleo_e_menor_e_avisa(self):
        unico, nucleo = build.montar_prompt(False), build.montar_prompt(True)
        self.assertLess(len(nucleo), len(unico))
        self.assertIn("versão compacta", nucleo)
        self.assertNotIn("ANEXO F", nucleo)

    def test_arquivos_gerados_commitados_estao_em_dia(self):
        """Falha se alguém editou a pasta-fonte e esqueceu de rodar `python build.py`."""
        self.assertEqual(build.desatualizados(build.artefatos_esperados()), [])


if __name__ == "__main__":
    unittest.main()
