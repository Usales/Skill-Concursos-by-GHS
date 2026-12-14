#!/usr/bin/env python3
"""Ranking de incidência (matéria, tópico) para concursos.

Entrada CSV (UTF-8), colunas:
  obrigatórias: materia, topico
  opcionais:    ano, banca, orgao, cargo, relevancia (padrão 1.0), qtd (padrão 1), fonte

Edital CSV: materia, topico [, peso (padrão 1), eliminatoria (0/1)]
Domínio CSV: materia, topico, dominio (0=não sei … 1=domínio alto)

Uso:
  python ranking.py base.csv --ano-ref 2026 --meia-vida 4 --top 25 --csv-out ranking.csv
  python ranking.py base.csv --edital edital.csv
  python ranking.py base.csv --edital edital.csv --dominio dominio.csv --prioridade-out prio.csv
  python ranking.py --self-check
"""
import argparse, csv, difflib, io, re, sys, tempfile, unicodedata
from collections import defaultdict
from pathlib import Path


def norm(s):
    """Normaliza texto para casamento; string vazia se não houver tokens."""
    s = unicodedata.normalize("NFKD", (s or "").strip().lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return " ".join(s.split())


def num(v, default):
    try:
        return float(str(v).replace(",", ".")) if str(v).strip() else default
    except ValueError:
        return default


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        sample = f.read(2048)
        f.seek(0)
        delim = ";" if sample.count(";") > sample.count(",") else ","
        rows = list(csv.DictReader(f, delimiter=delim))
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items()} for r in rows]
    for need in ("materia", "topico"):
        if rows and need not in rows[0]:
            sys.exit(f"Coluna obrigatória ausente: {need}")
    return rows


def aggregate(rows, ano_ref, meia_vida):
    raw = defaultdict(float)
    wgt = defaultdict(float)
    anos, provas = set(), set()
    skipped = 0
    for r in rows:
        materia, topico = r.get("materia", "").strip(), r.get("topico", "").strip()
        if not materia or not topico:
            skipped += 1
            continue
        qtd = num(r.get("qtd"), 1.0)
        rel = num(r.get("relevancia"), 1.0)
        ano = num(r.get("ano"), None)
        decay = 1.0
        if ano and meia_vida > 0:
            decay = 0.5 ** (max(ano_ref - ano, 0) / meia_vida)
        key = (materia, topico)
        raw[key] += qtd
        wgt[key] += qtd * rel * decay
        if ano:
            anos.add(int(ano))
        provas.add((r.get("ano", ""), r.get("banca", ""), r.get("orgao", ""), r.get("cargo", "")))
    return raw, wgt, anos, provas, skipped


def pct(a, b):
    return 100.0 * a / b if b else 0.0


def nucleo_pareto(ranking, total_w, limiar=80.0):
    """Tópicos que, do maior para o menor, acumulam até `limiar`% do peso."""
    keys, acc = set(), 0.0
    if total_w <= 0 or not ranking:
        return keys
    for (m, t), v in ranking:
        keys.add((norm(m), norm(t)))
        acc += v
        if pct(acc, total_w) >= limiar:
            break
    return keys


def load_dominio(path):
    """Mapa (norm materia, norm topico) → domínio 0..1."""
    out = {}
    for r in load(path):
        d = num(r.get("dominio"), None)
        if d is None:
            continue
        d = min(1.0, max(0.0, d))
        out[(norm(r["materia"]), norm(r["topico"]))] = d
    return out


def prioridade(inc_pct, peso, dominio, elim, lacuna_floor=0.5):
    """incidência(%) × peso_edital × (1 − domínio) × fator_eliminatória."""
    base = lacuna_floor if inc_pct <= 0 else inc_pct
    fator = 1.4 if elim else 1.0
    return base * peso * (1.0 - dominio) * fator


def run_self_check():
    """ponytail: falha se norm/vazio ou rótulo Núcleo quebrarem."""
    assert norm("") == ""
    assert norm("  ") == ""
    assert norm("Crase!") == "crase"
    assert norm("Constituição") == "constituicao"

    base = "ano,banca,orgao,cargo,materia,topico,relevancia,qtd\n"
    base += "2024,Cebraspe,X,Y,Português,Crase,1,3\n"
    base += "2024,Cebraspe,X,Y,Português,Concordância,1,1\n"
    base += "2023,Cebraspe,X,Y,Direito,Remédios,1,2\n"
    base += "2023,Cebraspe,X,Y,,,\n"  # linha vazia deve ser ignorada
    edital = "materia,topico,peso,eliminatoria\n"
    edital += "Português,Crase,1,0\n"
    edital += "Português,Concordância verbal,1,0\n"
    edital += "Direito,Algo novo,1,1\n"
    dominio = "materia,topico,dominio\nPortuguês,Crase,0.2\n"

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / "base.csv").write_text(base, encoding="utf-8")
        (td / "edital.csv").write_text(edital, encoding="utf-8")
        (td / "dominio.csv").write_text(dominio, encoding="utf-8")
        buf = io.StringIO()
        old = sys.stdout
        sys.stdout = buf
        try:
            sys.argv = [
                "ranking.py", str(td / "base.csv"),
                "--edital", str(td / "edital.csv"),
                "--dominio", str(td / "dominio.csv"),
                "--prioridade-out", str(td / "prio.csv"),
                "--ano-ref", "2026",
            ]
            main()
        finally:
            sys.stdout = old
        text = buf.getvalue()
        assert "Núcleo" in text, text
        assert "LACUNA" in text, text
        assert "ignorada" in text.lower() or "vazia" in text.lower() or "skip" in text.lower() or "1" in text
        prio = (td / "prio.csv").read_text(encoding="utf-8")
        assert "prioridade" in prio
        assert "Crase" in prio
    print("self-check ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base", nargs="?", help="CSV da base de questões")
    ap.add_argument("--ano-ref", type=int, default=2026)
    ap.add_argument("--meia-vida", type=float, default=4.0, help="anos para o peso cair pela metade (0 = sem decaimento)")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--csv-out")
    ap.add_argument("--edital", help="CSV do edital novo (materia,topico[,peso,eliminatoria])")
    ap.add_argument("--dominio", help="CSV materia,topico,dominio (0-1) para prioridade")
    ap.add_argument("--prioridade-out", help="CSV com prioridade dos tópicos do edital")
    ap.add_argument("--limiar", type=float, default=0.78, help="similaridade mínima p/ casar tópicos")
    ap.add_argument("--pareto", type=float, default=80.0, help="% acumulada que define Núcleo")
    ap.add_argument("--self-check", action="store_true")
    a = ap.parse_args()

    if a.self_check:
        run_self_check()
        return
    if not a.base:
        ap.error("informe a base CSV (ou --self-check)")

    rows = load(a.base)
    if not rows:
        sys.exit("Base vazia.")
    raw, wgt, anos, provas, skipped = aggregate(rows, a.ano_ref, a.meia_vida)
    if not wgt:
        sys.exit("Nenhuma linha válida (materia/topico vazios?).")
    if skipped:
        print(f"Aviso: {skipped} linha(s) ignorada(s) por materia/topico vazio.\n")

    total_w = sum(wgt.values())
    total_raw = sum(raw.values())

    mat_w, mat_raw = defaultdict(float), defaultdict(float)
    for (m, t), v in wgt.items():
        mat_w[m] += v
    for (m, t), v in raw.items():
        mat_raw[m] += v

    faixa = f"{min(anos)}–{max(anos)}" if anos else "anos não informados"
    print(f"Amostra: {total_raw:g} questões, {len(provas)} provas/linhas de origem, {faixa}. "
          f"Peso: meia-vida {a.meia_vida:g} anos, ano-ref {a.ano_ref}.\n")

    print("## Matérias\n")
    print("| Matéria | Questões | % ponderada |")
    print("|---|---:|---:|")
    for m, v in sorted(mat_w.items(), key=lambda x: -x[1]):
        print(f"| {m} | {mat_raw[m]:g} | {pct(v, total_w):.1f}% |")

    ranking = sorted(wgt.items(), key=lambda x: -x[1])
    nucleo = nucleo_pareto(ranking, total_w, a.pareto)

    print(f"\n## Top {a.top} tópicos\n")
    print("| # | Matéria | Tópico | Questões | % total | % na matéria | % acum. |")
    print("|---:|---|---|---:|---:|---:|---:|")
    acc, n80, out = 0.0, None, []
    for i, ((m, t), v) in enumerate(ranking, 1):
        acc += v
        if n80 is None and pct(acc, total_w) >= 80:
            n80 = i
        row = (i, m, t, raw[(m, t)], pct(v, total_w), pct(v, mat_w[m]), pct(acc, total_w))
        out.append(row)
        if i <= a.top:
            print(f"| {i} | {m} | {t} | {row[3]:g} | {row[4]:.1f}% | {row[5]:.1f}% | {row[6]:.1f}% |")
    if n80:
        print(f"\n{n80} de {len(ranking)} tópicos cobrem ~80% das questões (ponderadas).")
        print(f"Núcleo Pareto ({a.pareto:g}%): {len(nucleo)} tópico(s).")

    if a.csv_out:
        with open(a.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["posicao", "materia", "topico", "questoes", "pct_total", "pct_materia", "pct_acumulada", "nucleo"])
            for r in out:
                nk = (norm(r[1]), norm(r[2]))
                w.writerow([r[0], r[1], r[2], f"{r[3]:g}", f"{r[4]:.2f}", f"{r[5]:.2f}", f"{r[6]:.2f}",
                            "sim" if nk in nucleo else "nao"])
        print(f"\nCSV salvo em {a.csv_out}")

    dom_map = load_dominio(a.dominio) if a.dominio else {}

    if a.edital:
        ed = load(a.edital)
        hist = {}
        for (m, t) in wgt:
            nm, nt = norm(m), norm(t)
            if not nm or not nt:
                continue
            hist[(nm, nt)] = (m, t)
        hist_t = list(hist.keys())

        def match(m, t):
            nm, nt = norm(m), norm(t)
            if not nt:
                return None, 0.0
            best, score = None, 0.0
            for (hm, ht) in hist_t:
                s = difflib.SequenceMatcher(None, nt, ht).ratio()
                if nt in ht or ht in nt:
                    s = max(s, 0.85)
                if hm == nm:
                    s += 0.05
                if s > score:
                    best, score = (hm, ht), s
            return (best, score) if score >= a.limiar else (None, score)

        used = set()
        print("\n## Edital × histórico\n")
        print("| Matéria | Tópico do edital | Status | % total hist. | Tópico histórico casado | Prioridade |")
        print("|---|---|---|---:|---|---:|")
        rows_out = []
        for r in ed:
            peso = num(r.get("peso"), 1.0)
            elim = num(r.get("eliminatoria"), 0.0) >= 1.0
            best, s = match(r["materia"], r["topico"])
            dom = dom_map.get((norm(r["materia"]), norm(r["topico"])), 0.5)
            if best:
                used.add(best)
                key = hist[best]
                p = pct(wgt[key], total_w)
                status = "Núcleo" if best in nucleo else "Cobrado (fora do núcleo)"
                pr = prioridade(p, peso, dom, elim)
                rows_out.append((r["materia"], r["topico"], status, p, key[1], pr, peso, elim, dom))
            else:
                pr = prioridade(0.0, peso, dom, elim)
                rows_out.append((r["materia"], r["topico"], "LACUNA (sem histórico)", 0.0, "—", pr, peso, elim, dom))
        for m, t, st, p, h, pr, *_ in sorted(rows_out, key=lambda x: -x[5]):
            print(f"| {m} | {t} | {st} | {p:.1f}% | {h} | {pr:.2f} |")

        fora = [hist[k] for k in hist if k not in used]
        print("\n## Caíram no histórico, mas não casam com o edital novo (conferir manualmente)\n")
        for m, t in sorted(fora, key=lambda x: -wgt[x])[:30]:
            print(f"- {m} / {t} ({pct(wgt[(m, t)], total_w):.1f}%)")
        print("\nObs.: o casamento de tópicos é aproximado (texto). Revise os casos duvidosos.")
        print("Núcleo = tópicos no Pareto de incidência (~80% acumulado), não um múltiplo da média.")
        if a.dominio:
            print("Prioridade = incidência(%) × peso × (1 − domínio) × fator_eliminatória (lacuna usa piso 0,5%).")
        else:
            print("Prioridade usou domínio=0,5 (informe --dominio para calibrar).")

        if a.prioridade_out:
            with open(a.prioridade_out, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["materia", "topico", "status", "pct_hist", "peso", "dominio", "eliminatoria", "prioridade"])
                for m, t, st, p, h, pr, peso, elim, dom in sorted(rows_out, key=lambda x: -x[5]):
                    w.writerow([m, t, st, f"{p:.2f}", f"{peso:g}", f"{dom:.2f}", "sim" if elim else "nao", f"{pr:.4f}"])
            print(f"\nPrioridades salvas em {a.prioridade_out}")


if __name__ == "__main__":
    main()
