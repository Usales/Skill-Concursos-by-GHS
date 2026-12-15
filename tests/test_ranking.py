"""Testes do ranking.py. Rodar: python -m unittest discover -s tests -v"""
import contextlib
import csv
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "estudo-concursos" / "scripts"))
import ranking  # noqa: E402

EX = RAIZ / "examples"
GOLDEN = EX / "relatorio_exemplo.md"
ARGS_GOLDEN = [
    str(EX / "base_exemplo_FICTICIA.csv"), "--ano-ref", "2026", "--top", "10",
    "--edital", str(EX / "edital_exemplo_FICTICIO.csv"),
    "--edital-anterior", str(EX / "edital_anterior_exemplo_FICTICIO.csv"),
]


def linha(materia, topico, **extra):
    d = {"materia": materia, "topico": topico}
    d.update({k: str(v) for k, v in extra.items()})
    return d


def rodar_cli(args):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        ranking.main(args)
    return saida.getvalue()


class TestTexto(unittest.TestCase):
    def test_norm_sempre_devolve_string(self):
        # Regressão: antes devolvia [] para texto vazio e quebrava o cruzamento com o edital.
        for entrada in ("", "   ", None, "!!!", "???"):
            self.assertEqual(ranking.norm(entrada), "")
            self.assertIsInstance(ranking.norm(entrada), str)

    def test_norm_tira_acento_caixa_e_pontuacao(self):
        self.assertEqual(ranking.norm("  Concordância   VERBAL! "), "concordancia verbal")

    def test_norm_topico_remove_palavras_vazias(self):
        self.assertEqual(ranking.norm_topico("Uso da crase"), "crase")
        self.assertEqual(ranking.norm_topico("de da"), "de da")  # nada sobra: mantém o texto

    def test_num_aceita_virgula_e_vazio(self):
        self.assertEqual(ranking.num("0,8", 1.0), 0.8)
        self.assertEqual(ranking.num("", 1.0), 1.0)
        self.assertEqual(ranking.num("abc", 1.0), 1.0)
        self.assertIsNone(ranking.num(None, None))

    def test_dominio_aceita_percentual(self):
        self.assertEqual(ranking.dominio_0a1("0,7"), 0.7)
        self.assertEqual(ranking.dominio_0a1("70"), 0.7)
        self.assertEqual(ranking.dominio_0a1("150"), 1.0)
        self.assertEqual(ranking.dominio_0a1(""), 0.0)


class TestAnalise(unittest.TestCase):
    def test_peso_por_recencia(self):
        rows = [linha("P", "Crase", ano=2021), linha("P", "Crase", ano=2025), linha("P", "Outro", ano=2025)]
        an = ranking.analisar(rows, ano_ref=2026, meia_vida=4)
        w = an["_ponderado"]
        self.assertAlmostEqual(w[("p", "crase")], 0.5 ** (5 / 4) + 0.5 ** (1 / 4), places=6)
        self.assertEqual(an["_bruto"][("p", "crase")], 2)

    def test_agrupa_variacoes_de_escrita(self):
        rows = [linha("Português", "Crase"), linha("portugues", "CRASE "), linha("Português", "crase!")]
        an = ranking.analisar(rows, 2026)
        self.assertEqual(len(an["topicos"]), 1)
        self.assertEqual(an["topicos"][0]["questoes"], 3)

    def test_linhas_sem_topico_sao_ignoradas_e_avisadas(self):
        rows = [linha("P", "Crase"), linha("P", ""), linha("P", "!!!"), linha("", "X")]
        an = ranking.analisar(rows, 2026)
        self.assertEqual(an["total_questoes"], 1)
        self.assertTrue(any("ignorada" in a for a in an["avisos"]))

    def test_nucleo_inclui_o_topico_mais_frequente(self):
        # Regressão: antes, em bases pequenas, nenhum tópico chegava a ser "Núcleo".
        rows = [linha("P", "A", qtd=5), linha("P", "B", qtd=3), linha("P", "C", qtd=1), linha("P", "D", qtd=1)]
        an = ranking.analisar(rows, 2026, meia_vida=0)
        nucleo = [t["topico"] for t in an["topicos"] if t["nucleo"]]
        self.assertIn("A", nucleo)

    def test_pareto_80_exato(self):
        # 50 + 30 = 80% exatos: o terceiro tópico NÃO entra no núcleo.
        rows = [linha("P", "A", qtd=50), linha("P", "B", qtd=30), linha("P", "C", qtd=10), linha("P", "D", qtd=10)]
        an = ranking.analisar(rows, 2026, meia_vida=0)
        self.assertEqual([t["nucleo"] for t in an["topicos"]], [True, True, False, False])
        self.assertEqual(an["n80"], 2)

    def test_avisos_de_amostra_tipos_e_confianca(self):
        rows = [
            linha("P", "A", tipo="item", confianca="0.4"),
            linha("P", "B", tipo="questao", confianca="0.9"),
        ]
        an = ranking.analisar(rows, 2026, min_amostra=30)
        texto = " ".join(an["avisos"])
        self.assertIn("Amostra pequena", texto)
        self.assertIn("mistura tipos", texto)
        self.assertIn("confiança", texto)

    def test_ano_invalido_nao_quebra(self):
        an = ranking.analisar([linha("P", "A", ano="abc"), linha("P", "B", ano=1500)], 2026)
        self.assertIsNone(an["anos"])


class TestEdital(unittest.TestCase):
    def setUp(self):
        base = [linha("Português", "Crase", qtd=10), linha("Português", "Concordância verbal", qtd=6),
                linha("Direito", "Direitos fundamentais", qtd=8), linha("Direito", "Poder Executivo", qtd=1)]
        self.an = ranking.analisar(base, 2026, meia_vida=0)

    def casar(self, edital, **kw):
        return ranking.cruzar_edital(self.an, edital, **kw)

    def status(self, cr, topico):
        return next(l["status"] for l in cr["linhas"] if l["topico"] == topico)

    def test_casamento_aproximado(self):
        cr = self.casar([linha("Português", "Uso da crase"),
                         linha("Português", "Concordância verbal e nominal"),
                         linha("Direito", "Direitos e garantias fundamentais")])
        self.assertTrue(all(l["casado"] != "—" for l in cr["linhas"]))

    def test_status(self):
        cr = self.casar([linha("Português", "Uso da crase"), linha("Direito", "Poder Executivo"),
                         linha("Direito", "Tema inédito")])
        self.assertEqual(self.status(cr, "Uso da crase"), "Núcleo")
        self.assertEqual(self.status(cr, "Poder Executivo"), "Raro (1 questão)")
        self.assertEqual(self.status(cr, "Tema inédito"), "Lacuna (sem histórico)")

    def test_nao_casa_materias_diferentes_por_acaso(self):
        cr = self.casar([linha("Informática", "Crase")])
        self.assertEqual(cr["linhas"][0]["casado"], "—")

    def test_nomes_diferentes_da_mesma_materia_casam(self):
        # O edital costuma chamar a matéria de outro jeito que o histórico.
        base = [linha("Português", "Crase", qtd=5), linha("Informática", "Segurança da informação", qtd=5)]
        an = ranking.analisar(base, 2026, meia_vida=0)
        cr = ranking.cruzar_edital(an, [linha("Língua Portuguesa", "Crase"),
                                        linha("Conhecimentos de Informática", "Segurança da informação")])
        self.assertTrue(all(l["casado"] != "—" for l in cr["linhas"]))

    def test_topicos_vazios_no_edital_nao_quebram(self):
        # Regressão do crash 'unhashable type: list'.
        cr = self.casar([linha("Português", "???"), linha("Português", ""), linha("Português", "Crase")])
        self.assertEqual(len(cr["linhas"]), 1)
        self.assertTrue(any("ignorada" in a for a in cr["avisos"]))

    def test_prioridade_dominio_peso_e_eliminatoria(self):
        cr = self.casar([
            linha("Português", "Crase", peso=1, eliminatoria="não", dominio="0"),
            linha("Português", "Concordância verbal", peso=1, eliminatoria="não", dominio="1"),
        ], fator_elim=1.4)
        crase = next(l for l in cr["linhas"] if l["topico"] == "Crase")
        conc = next(l for l in cr["linhas"] if l["topico"] == "Concordância verbal")
        self.assertEqual(crase["prioridade"], 100.0)
        self.assertEqual(conc["prioridade"], 0.0)  # domina 100%: nada a priorizar

        cr = self.casar([
            linha("Português", "Crase", eliminatoria="sim", dominio="0"),
            linha("Português", "Concordância verbal", eliminatoria="não", dominio="0"),
        ], fator_elim=2.0)
        p = {l["topico"]: l["prioridade_bruta"] for l in cr["linhas"]}
        self.assertAlmostEqual(p["Crase"] / (self.an["topicos"][0]["pct_total"] * 2.0), 1.0, places=6)

    def test_avisa_quando_faltam_dominio_e_peso(self):
        cr = self.casar([linha("Português", "Crase")])
        texto = " ".join(cr["avisos"])
        self.assertIn("domínio não informado", texto)
        self.assertIn("Pesos", texto)

    def test_topico_sem_historico_tem_prioridade_minima(self):
        cr = self.casar([linha("Português", "Tema inédito", dominio="0"), linha("Português", "Crase", dominio="1")])
        inedito = next(l for l in cr["linhas"] if l["topico"] == "Tema inédito")
        self.assertGreater(inedito["prioridade_bruta"], 0)

    def test_edital_anterior_novo_e_saiu(self):
        novo = [linha("Português", "Crase"), linha("Português", "Colocação pronominal")]
        ant = [linha("Português", "Uso da crase"), linha("Português", "Regência")]
        cr = self.casar(novo, anterior_rows=ant)
        n = {l["topico"]: l["novo"] for l in cr["linhas"]}
        self.assertFalse(n["Crase"])
        self.assertTrue(n["Colocação pronominal"])
        self.assertEqual([s["topico"] for s in cr["saiu"]], ["Regência"])

    def test_historico_fora_do_edital_e_listado(self):
        cr = self.casar([linha("Português", "Crase")])
        fora = [f["topico"] for f in cr["fora"]]
        self.assertIn("Direitos fundamentais", fora)
        self.assertNotIn("Crase", fora)


class TestCLI(unittest.TestCase):
    def escrever(self, pasta, nome, linhas, delim=","):
        caminho = Path(pasta) / nome
        with open(caminho, "w", newline="", encoding="utf-8") as f:
            csv.writer(f, delimiter=delim).writerows(linhas)
        return str(caminho)

    def test_cabecalhos_com_acento_e_ponto_e_virgula(self):
        with tempfile.TemporaryDirectory() as d:
            base = self.escrever(d, "b.csv", [["Matéria", "Tópico", "Ano"], ["Português", "Crase", "2025"]], ";")
            saida = rodar_cli([base, "--ano-ref", "2026"])
        self.assertIn("Crase", saida)

    def test_coluna_obrigatoria_ausente_da_erro_claro(self):
        with tempfile.TemporaryDirectory() as d:
            base = self.escrever(d, "b.csv", [["materia", "assunto"], ["P", "Crase"]])
            with self.assertRaises(SystemExit) as ctx:
                rodar_cli([base])
        self.assertIn("topico", str(ctx.exception))

    def test_arquivo_inexistente_da_erro_claro(self):
        with self.assertRaises(SystemExit) as ctx:
            rodar_cli(["nao_existe.csv"])
        self.assertIn("Não consegui abrir", str(ctx.exception))

    def test_base_so_com_linhas_invalidas(self):
        with tempfile.TemporaryDirectory() as d:
            base = self.escrever(d, "b.csv", [["materia", "topico"], ["P", ""]])
            with self.assertRaises(SystemExit):
                rodar_cli([base])

    def test_saidas_csv_e_json(self):
        with tempfile.TemporaryDirectory() as d:
            out_csv, out_json = os.path.join(d, "r.csv"), os.path.join(d, "r.json")
            rodar_cli(ARGS_GOLDEN + ["--csv-out", out_csv, "--json-out", out_json])
            with open(out_json, encoding="utf-8") as f:
                dados = json.load(f)
            self.assertEqual(dados["total_questoes"], 156)
            self.assertIn("edital", dados)
            with open(out_csv, encoding="utf-8") as f:
                linhas = list(csv.reader(f))
            self.assertEqual(linhas[0][-1], "nucleo")
            self.assertEqual(len(linhas) - 1, 15)

    def test_relatorio_de_exemplo_nao_mudou(self):
        """Teste de regressão (golden). Se a mudança for intencional: UPDATE_GOLDEN=1 python -m unittest ..."""
        atual = rodar_cli(ARGS_GOLDEN)
        if os.environ.get("UPDATE_GOLDEN") == "1":
            GOLDEN.write_text(atual, encoding="utf-8")
        self.assertEqual(atual, GOLDEN.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
