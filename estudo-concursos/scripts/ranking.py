#!/usr/bin/env python3
"""ranking.py (v1.3) — ranking de incidência por matéria/tópico e cruzamento com o edital.

Só usa a biblioteca padrão do Python 3.11+. Não acessa a internet.

Base de questões (CSV, UTF-8, vírgula ou ponto e vírgula)
  obrigatórias: materia, topico
  opcionais   : ano, banca, orgao, cargo, qtd (padrão 1), relevancia (0 a 1, padrão 1),
                tipo (item | questao), confianca (0 a 1), fonte

Edital (CSV)
  obrigatórias: materia, topico
  opcionais   : peso (padrão 1), eliminatoria (sim/não), dominio (0 a 1; 0 = não sei, 1 = domino)

Uso
  python ranking.py base.csv
  python ranking.py base.csv --edital edital.csv --edital-anterior edital_antigo.csv --csv-out rank.csv

Pontos de projeto (para quem for evoluir o script)
  * Linhas sem matéria ou tópico são ignoradas e contadas; nunca derrubam o script.
  * Matérias/tópicos são agrupados por texto normalizado (sem acento, caixa ou pontuação).
  * "Núcleo" = tópicos que formam os primeiros 80% da incidência ponderada (curva de Pareto).
  * O casamento de tópicos do edital com o histórico é APROXIMADO: sempre mostrar o tópico
    casado para o usuário conferir.
"""
import argparse
import csv
import datetime
import difflib
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict

VERSAO = "1.3"

# Palavras que não ajudam a distinguir tópicos ("Uso da crase" ~ "Crase").
PALAVRAS_VAZIAS = {
    "de", "da", "do", "das", "dos", "e", "a", "o", "as", "os", "em", "no", "na",
    "nos", "nas", "para", "por", "com", "uso", "nocoes", "nocao",
}
VERDADEIRO = {"1", "s", "sim", "x", "true", "yes", "y", "verdadeiro"}


# ----------------------------------------------------------------------------
# Utilidades de texto e números
# ----------------------------------------------------------------------------
def norm(s):
    """Minúsculas, sem acento e sem pontuação. Sempre devolve str (possivelmente vazia)."""
    s = unicodedata.normalize("NFKD", str(s or "").strip().lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9 ]+", " ", s).split())


def norm_topico(s):
    """Como norm(), sem palavras vazias. Se sobrar nada, devolve norm(s)."""
    base = norm(s)
    tokens = [t for t in base.split() if t not in PALAVRAS_VAZIAS]
    return " ".join(tokens) if tokens else base


def num(valor, padrao):
    """Converte para float aceitando vírgula decimal; devolve `padrao` se vazio/inválido."""
    try:
        texto = str(valor).strip().replace(",", ".")
        return float(texto) if texto else padrao
    except (ValueError, TypeError):
        return padrao


def pct(parte, total):
    return 100.0 * parte / total if total else 0.0


def eh_verdadeiro(valor):
    return norm(valor) in VERDADEIRO


def dominio_0a1(valor):
    """Aceita 0–1 ou 0–100 (70 vira 0,7). Valores fora da faixa são limitados."""
    d = num(valor, 0.0)
    if d > 1.0:
        d = d / 100.0
    return min(max(d, 0.0), 1.0)


# ----------------------------------------------------------------------------
# Leitura de CSV
# ----------------------------------------------------------------------------
def carregar(caminho, obrigatorias=("materia", "topico")):
    try:
        arquivo = open(caminho, newline="", encoding="utf-8-sig")
    except OSError as e:
        sys.exit(f"Não consegui abrir {caminho}: {e.strerror}")
    with arquivo:
        amostra = arquivo.read(4096)
        arquivo.seek(0)
        delim = ";" if amostra.count(";") > amostra.count(",") else ","
        leitor = csv.DictReader(arquivo, delimiter=delim)
        rows = []
        for r in leitor:
            rows.append(
                {
                    norm(k).replace(" ", "_"): (v or "").strip() if isinstance(v, str) or v is None else ""
                    for k, v in r.items()
                    if k is not None
                }
            )
    if not rows:
        sys.exit(f"{caminho}: arquivo vazio.")
    faltando = [c for c in obrigatorias if c not in rows[0]]
    if faltando:
        sys.exit(f"{caminho}: coluna(s) obrigatória(s) ausente(s): {', '.join(faltando)}")
    return rows


def limpar(rows):
    """Remove linhas sem matéria ou sem tópico. Devolve (linhas_ok, quantidade_ignorada)."""
    ok = [r for r in rows if norm(r.get("materia")) and norm(r.get("topico"))]
    return ok, len(rows) - len(ok)


# ----------------------------------------------------------------------------
# Análise do histórico
# ----------------------------------------------------------------------------
def analisar(rows, ano_ref, meia_vida=4.0, min_amostra=30, min_confianca=0.7):
    rows, ignoradas = limpar(rows)
    if not rows:
        sys.exit("Base sem nenhuma linha válida (matéria e tópico preenchidos).")

    bruto = defaultdict(float)
    ponderado = defaultdict(float)
    nomes = {}
    mat_nomes = {}
    anos, provas = set(), set()
    tipos = Counter()
    baixa_confianca = []

    for r in rows:
        qtd = max(num(r.get("qtd"), 1.0), 0.0)
        rel = max(num(r.get("relevancia"), 1.0), 0.0)
        ano = num(r.get("ano"), None)
        if ano is not None and not (1980 <= ano <= 2100):
            ano = None
        decaimento = 1.0
        if ano is not None and meia_vida > 0:
            decaimento = 0.5 ** (max(ano_ref - ano, 0) / meia_vida)

        chave = (norm(r["materia"]), norm(r["topico"]))
        nomes.setdefault(chave, (r["materia"], r["topico"]))
        mat_nomes.setdefault(chave[0], r["materia"])
        bruto[chave] += qtd
        ponderado[chave] += qtd * rel * decaimento

        if ano is not None:
            anos.add(int(ano))
        provas.add((r.get("ano", ""), r.get("banca", ""), r.get("orgao", ""), r.get("cargo", "")))
        tipo = norm(r.get("tipo"))
        if tipo:
            tipos[tipo] += qtd
        conf = num(r.get("confianca"), None)
        if conf is not None and conf < min_confianca:
            baixa_confianca.append((r["materia"], r["topico"], r.get("ano", ""), r.get("fonte", "")))

    total_w = sum(ponderado.values())
    total_raw = sum(bruto.values())

    mat_w, mat_raw = defaultdict(float), defaultdict(float)
    for (m, _), v in ponderado.items():
        mat_w[m] += v
    for (m, _), v in bruto.items():
        mat_raw[m] += v

    ordem = sorted(ponderado.items(), key=lambda kv: (-kv[1], kv[0]))
    topicos, nucleo, acum, n80 = [], set(), 0.0, None
    for pos, (chave, peso) in enumerate(ordem, 1):
        if acum < 80.0 - 1e-9:  # entra no Núcleo enquanto o acumulado ANTES dele ainda é < 80%
            nucleo.add(chave)
        acum += pct(peso, total_w)
        if n80 is None and acum >= 80.0 - 1e-9:
            n80 = pos
        m_disp, t_disp = nomes[chave]
        topicos.append(
            {
                "pos": pos,
                "materia": m_disp,
                "topico": t_disp,
                "questoes": bruto[chave],
                "pct_total": pct(peso, total_w),
                "pct_materia": pct(peso, mat_w[chave[0]]),
                "pct_acumulada": acum,
                "nucleo": chave in nucleo,
            }
        )

    materias = [
        {"materia": mat_nomes[m], "questoes": mat_raw[m], "pct": pct(v, total_w)}
        for m, v in sorted(mat_w.items(), key=lambda kv: (-kv[1], kv[0]))
    ]

    avisos = []
    if ignoradas:
        avisos.append(f"{ignoradas} linha(s) sem matéria ou tópico foram ignoradas.")
    for m in materias:
        if m["questoes"] < min_amostra:
            avisos.append(
                f"Amostra pequena em {m['materia']}: {m['questoes']:g} questões (< {min_amostra}). "
                "Trate os percentuais como indício, não como regra."
            )
    if total_raw < min_amostra:
        avisos.append(f"Amostra total pequena: {total_raw:g} questões.")
    if len(tipos) > 1:
        partes = ", ".join(f"{k}: {v:g}" for k, v in sorted(tipos.items()))
        avisos.append(
            f"A base mistura tipos de unidade ({partes}). Percentuais entre bancas com unidades "
            "diferentes (item certo/errado × múltipla escolha) não são diretamente comparáveis."
        )
    if baixa_confianca:
        avisos.append(
            f"{len(baixa_confianca)} linha(s) com confiança < {min_confianca:g} na classificação: conferir manualmente."
        )

    return {
        "versao": VERSAO,
        "ano_ref": ano_ref,
        "meia_vida": meia_vida,
        "total_questoes": total_raw,
        "provas": len(provas),
        "anos": [min(anos), max(anos)] if anos else None,
        "materias": materias,
        "topicos": topicos,
        "n80": n80,
        "avisos": avisos,
        "tipos": dict(tipos),
        "baixa_confianca": baixa_confianca,
        "_bruto": bruto,
        "_ponderado": ponderado,
        "_nomes": nomes,
        "_nucleo": nucleo,
        "_total_w": total_w,
    }


# ----------------------------------------------------------------------------
# Cruzamento com o edital
# ----------------------------------------------------------------------------
def materias_compativeis(a, b):
    """True se as matérias (já normalizadas) parecem a mesma: "portugues" ~ "lingua portuguesa"."""
    if not a or not b:
        return False
    return a in b or b in a or difflib.SequenceMatcher(None, a, b).ratio() >= 0.75


def similaridade(mat_a, top_a, mat_b, top_b):
    """Similaridade 0–1 entre dois tópicos (aproximada; sempre conferir)."""
    ta, tb = norm_topico(top_a), norm_topico(top_b)
    if not ta or not tb:
        return 0.0
    if ta == tb:
        s = 1.0
    else:
        s = difflib.SequenceMatcher(None, ta, tb).ratio()
        a, b = set(ta.split()), set(tb.split())
        menor = a if len(a) <= len(b) else b
        if menor and menor <= (a & b):  # todas as palavras do tópico menor estão no maior
            if len(menor) >= 2:
                s = max(s, 0.9)
            elif len(next(iter(menor))) >= 5:
                s = max(s, 0.8)
    ma, mb = norm(mat_a), norm(mat_b)
    if ma == mb:
        s += 0.05
    elif not materias_compativeis(ma, mb):
        s = min(s, 0.7)  # outra matéria: não casa com o limiar padrão (evita "Princípios" de matérias diferentes)
    return min(s, 1.0)


def melhor_casamento(materia, topico, candidatos, limiar):
    """candidatos: lista de (chave, materia, topico). Devolve (chave, score) ou (None, melhor_score)."""
    melhor, score = None, 0.0
    for chave, m, t in candidatos:
        s = similaridade(materia, topico, m, t)
        if s > score:
            melhor, score = chave, s
    return (melhor, score) if score >= limiar else (None, score)


def cruzar_edital(an, edital_rows, limiar=0.78, fator_elim=1.4, anterior_rows=None):
    edital, ign_ed = limpar(edital_rows)
    if not edital:
        sys.exit("Edital sem nenhuma linha válida (matéria e tópico preenchidos).")
    nomes = an["_nomes"]
    candidatos = [(k, m, t) for k, (m, t) in nomes.items()]
    tem_peso = any("peso" in r for r in edital)
    tem_elim = any("eliminatoria" in r for r in edital)
    tem_dom = any("dominio" in r for r in edital)

    n_topicos = max(len(an["topicos"]), 1)
    piso = 0.5 * (100.0 / n_topicos)  # tópico sem histórico não vale zero: meia fatia média

    ant_cands = None
    if anterior_rows is not None:
        ant, _ = limpar(anterior_rows)
        ant_cands = [((i,), r["materia"], r["topico"]) for i, r in enumerate(ant)]

    linhas, usados = [], set()
    for r in edital:
        chave, score = melhor_casamento(r["materia"], r["topico"], candidatos, limiar)
        if chave is not None:
            usados.add(chave)
            bruto = an["_bruto"][chave]
            incidencia = pct(an["_ponderado"][chave], an["_total_w"])
            if chave in an["_nucleo"]:
                status = "Núcleo"
            elif bruto <= 1:
                status = "Raro (1 questão)"
            else:
                status = "Cobrado"
            casado = nomes[chave][1]
        else:
            bruto, incidencia, status, casado = 0.0, 0.0, "Lacuna (sem histórico)", "—"

        peso = max(num(r.get("peso"), 1.0), 0.0)
        elim = eh_verdadeiro(r.get("eliminatoria"))
        dom = dominio_0a1(r.get("dominio"))
        base = max(incidencia, piso)
        bruta = base * peso * (1.0 - dom) * (fator_elim if elim else 1.0)

        novo = False
        if ant_cands is not None:
            c, _ = melhor_casamento(r["materia"], r["topico"], ant_cands, limiar)
            novo = c is None

        linhas.append(
            {
                "materia": r["materia"],
                "topico": r["topico"],
                "status": status,
                "pct_total": incidencia,
                "questoes": bruto,
                "casado": casado,
                "peso": peso,
                "eliminatoria": elim,
                "dominio": dom,
                "prioridade_bruta": bruta,
                "novo": novo,
            }
        )

    maior = max((l["prioridade_bruta"] for l in linhas), default=0.0)
    for l in linhas:
        l["prioridade"] = 100.0 * l["prioridade_bruta"] / maior if maior else 0.0
    linhas.sort(key=lambda l: (-l["prioridade"], -l["pct_total"], l["topico"]))

    fora = [
        {"materia": nomes[k][0], "topico": nomes[k][1], "pct_total": pct(an["_ponderado"][k], an["_total_w"])}
        for k in sorted(nomes, key=lambda k: -an["_ponderado"][k])
        if k not in usados
    ]

    saiu = []
    if anterior_rows is not None:
        novos_cands = [((i,), r["materia"], r["topico"]) for i, r in enumerate(edital)]
        for r in ant:
            c, _ = melhor_casamento(r["materia"], r["topico"], novos_cands, limiar)
            if c is None:
                saiu.append({"materia": r["materia"], "topico": r["topico"]})

    avisos = []
    if ign_ed:
        avisos.append(f"{ign_ed} linha(s) do edital sem matéria ou tópico foram ignoradas.")
    if not tem_dom:
        avisos.append("Nível de domínio não informado: assumi 0 (não sei) em todos os tópicos.")
    if not tem_peso:
        avisos.append("Pesos das matérias não informados: assumi peso 1 em todos os tópicos.")
    avisos.append(
        f"Prioridade = incidência × peso × (1 − domínio) × {fator_elim:g} se eliminatória; "
        f"tópico sem histórico usa incidência mínima de {piso:.1f}% (meia fatia média)."
    )
    return {
        "linhas": linhas,
        "fora": fora,
        "saiu": saiu,
        "avisos": avisos,
        "colunas": {"peso": tem_peso, "eliminatoria": tem_elim, "dominio": tem_dom},
        "comparou_anterior": anterior_rows is not None,
    }


# ----------------------------------------------------------------------------
# Saída em Markdown
# ----------------------------------------------------------------------------
def fmt(n):
    return f"{n:g}"


def imprimir_ranking(an, topo):
    faixa = f"{an['anos'][0]}–{an['anos'][1]}" if an["anos"] else "anos não informados"
    print(
        f"Amostra: {fmt(an['total_questoes'])} questões, {an['provas']} provas/linhas de origem, "
        f"{faixa}. Peso: meia-vida {fmt(an['meia_vida'])} anos, ano-ref {an['ano_ref']}.\n"
    )
    for aviso in an["avisos"]:
        print(f"> ⚠️ {aviso}")
    if an["avisos"]:
        print()

    print("## Matérias\n")
    print("| Matéria | Questões | % ponderada |")
    print("|---|---:|---:|")
    for m in an["materias"]:
        print(f"| {m['materia']} | {fmt(m['questoes'])} | {m['pct']:.1f}% |")

    print(f"\n## Top {topo} tópicos\n")
    print("| # | Matéria | Tópico | Questões | % total | % na matéria | % acum. |")
    print("|---:|---|---|---:|---:|---:|---:|")
    for t in an["topicos"][:topo]:
        print(
            f"| {t['pos']} | {t['materia']} | {t['topico']} | {fmt(t['questoes'])} | "
            f"{t['pct_total']:.1f}% | {t['pct_materia']:.1f}% | {t['pct_acumulada']:.1f}% |"
        )
    if an["n80"]:
        print(f"\n{an['n80']} de {len(an['topicos'])} tópicos cobrem ~80% das questões (ponderadas).")


def imprimir_edital(cr):
    col = cr["colunas"]
    cab = ["Matéria", "Tópico do edital", "Status"]
    alinh = ["---", "---", "---"]
    if cr["comparou_anterior"]:
        cab.append("Mudança")
        alinh.append("---")
    cab += ["% total hist.", "Prioridade"]
    alinh += ["---:", "---:"]
    if col["peso"]:
        cab.append("Peso")
        alinh.append("---:")
    if col["eliminatoria"]:
        cab.append("Elim.")
        alinh.append(":---:")
    if col["dominio"]:
        cab.append("Domínio")
        alinh.append("---:")
    cab.append("Tópico histórico casado")
    alinh.append("---")

    print("\n## Edital × histórico\n")
    for aviso in cr["avisos"]:
        print(f"> ℹ️ {aviso}")
    print()
    print("| " + " | ".join(cab) + " |")
    print("|" + "|".join(alinh) + "|")
    for l in cr["linhas"]:
        cel = [l["materia"], l["topico"], l["status"]]
        if cr["comparou_anterior"]:
            cel.append("Novo no edital" if l["novo"] else "—")
        cel += [f"{l['pct_total']:.1f}%", f"{l['prioridade']:.0f}"]
        if col["peso"]:
            cel.append(fmt(l["peso"]))
        if col["eliminatoria"]:
            cel.append("sim" if l["eliminatoria"] else "não")
        if col["dominio"]:
            cel.append(f"{l['dominio']:.0%}")
        cel.append(l["casado"])
        print("| " + " | ".join(cel) + " |")

    if cr["saiu"]:
        print("\n## Saíram do edital (estavam no anterior)\n")
        for s in cr["saiu"]:
            print(f"- {s['materia']} / {s['topico']}")
    print("\n## Caíram no histórico, mas não casam com o edital novo (conferir manualmente)\n")
    if cr["fora"]:
        for f in cr["fora"][:30]:
            print(f"- {f['materia']} / {f['topico']} ({f['pct_total']:.1f}%)")
    else:
        print("- (nenhum)")
    print("\nObs.: o casamento de tópicos é aproximado (texto). Revise os casos duvidosos.")


def salvar_csv(an, caminho):
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["posicao", "materia", "topico", "questoes", "pct_total", "pct_materia", "pct_acumulada", "nucleo"])
        for t in an["topicos"]:
            w.writerow(
                [
                    t["pos"], t["materia"], t["topico"], fmt(t["questoes"]),
                    f"{t['pct_total']:.2f}", f"{t['pct_materia']:.2f}", f"{t['pct_acumulada']:.2f}",
                    "sim" if t["nucleo"] else "não",
                ]
            )


def salvar_json(an, cr, caminho):
    publico = {k: v for k, v in an.items() if not k.startswith("_")}
    if cr is not None:
        publico["edital"] = cr
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(publico, f, ensure_ascii=False, indent=2)


# ----------------------------------------------------------------------------
# CLI
# ----------------------------------------------------------------------------
def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # evita erro de acentos no console do Windows

    ap = argparse.ArgumentParser(description="Ranking de incidência por matéria/tópico e cruzamento com o edital.")
    ap.add_argument("base", help="CSV com a base de questões classificadas")
    ap.add_argument("--ano-ref", type=int, default=datetime.date.today().year, help="ano de referência (padrão: ano atual)")
    ap.add_argument("--meia-vida", type=float, default=4.0, help="meia-vida da recência em anos (0 = sem decaimento)")
    ap.add_argument("--top", type=int, default=25, help="quantos tópicos listar")
    ap.add_argument("--min-amostra", type=int, default=30, help="aviso de amostra pequena por matéria")
    ap.add_argument("--min-confianca", type=float, default=0.7, help="abaixo disso a linha é sinalizada")
    ap.add_argument("--csv-out", help="salva o ranking completo em CSV")
    ap.add_argument("--json-out", help="salva ranking (e edital) em JSON")
    ap.add_argument("--edital", help="CSV do edital novo")
    ap.add_argument("--edital-anterior", help="CSV do edital anterior (marca 'Novo no edital' e lista o que saiu)")
    ap.add_argument("--limiar", type=float, default=0.78, help="similaridade mínima para casar tópicos")
    ap.add_argument("--fator-eliminatoria", type=float, default=1.4, help="multiplicador de prioridade p/ matéria eliminatória")
    a = ap.parse_args(argv)

    an = analisar(carregar(a.base), a.ano_ref, a.meia_vida, a.min_amostra, a.min_confianca)
    imprimir_ranking(an, a.top)

    if a.csv_out:
        salvar_csv(an, a.csv_out)
        print(f"\nCSV salvo em {a.csv_out}")

    cr = None
    if a.edital:
        anterior = carregar(a.edital_anterior) if a.edital_anterior else None
        cr = cruzar_edital(an, carregar(a.edital), a.limiar, a.fator_eliminatoria, anterior)
        imprimir_edital(cr)

    if a.json_out:
        salvar_json(an, cr, a.json_out)
        print(f"\nJSON salvo em {a.json_out}")


if __name__ == "__main__":
    main()
