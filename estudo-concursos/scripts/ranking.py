#!/usr/bin/env python3
"""Ranking de incidência (matéria, tópico) para concursos.

Entrada CSV (UTF-8), colunas:
  obrigatórias: materia, topico
  opcionais:    ano, banca, orgao, cargo, relevancia (padrão 1.0), qtd (padrão 1), fonte

Uso:
  python ranking.py base.csv --ano-ref 2026 --meia-vida 4 --top 25 --csv-out ranking.csv
  python ranking.py base.csv --edital edital.csv     # cruza com o edital (colunas: materia,topico)
"""
import argparse, csv, difflib, re, sys, unicodedata
from collections import defaultdict


def norm(s):
    s = unicodedata.normalize("NFKD", (s or "").strip().lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]+", " ", s).split() and " ".join(re.sub(r"[^a-z0-9 ]+", " ", s).split())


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
    for r in rows:
        qtd = num(r.get("qtd"), 1.0)
        rel = num(r.get("relevancia"), 1.0)
        ano = num(r.get("ano"), None)
        decay = 1.0
        if ano and meia_vida > 0:
            decay = 0.5 ** (max(ano_ref - ano, 0) / meia_vida)
        key = (r["materia"].strip(), r["topico"].strip())
        raw[key] += qtd
        wgt[key] += qtd * rel * decay
        if ano:
            anos.add(int(ano))
        provas.add((r.get("ano", ""), r.get("banca", ""), r.get("orgao", ""), r.get("cargo", "")))
    return raw, wgt, anos, provas


def pct(a, b):
    return 100.0 * a / b if b else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("--ano-ref", type=int, default=2026)
    ap.add_argument("--meia-vida", type=float, default=4.0, help="anos para o peso cair pela metade (0 = sem decaimento)")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--csv-out")
    ap.add_argument("--edital", help="CSV do edital novo (materia,topico)")
    ap.add_argument("--limiar", type=float, default=0.78, help="similaridade mínima p/ casar tópicos")
    a = ap.parse_args()

    rows = load(a.base)
    if not rows:
        sys.exit("Base vazia.")
    raw, wgt, anos, provas = aggregate(rows, a.ano_ref, a.meia_vida)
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

    if a.csv_out:
        with open(a.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["posicao", "materia", "topico", "questoes", "pct_total", "pct_materia", "pct_acumulada"])
            for r in out:
                w.writerow([r[0], r[1], r[2], f"{r[3]:g}", f"{r[4]:.2f}", f"{r[5]:.2f}", f"{r[6]:.2f}"])
        print(f"\nCSV salvo em {a.csv_out}")

    if a.edital:
        ed = load(a.edital)
        hist = {(norm(m), norm(t)): (m, t) for (m, t) in wgt}
        hist_t = list(hist.keys())

        def match(m, t):
            nm, nt = norm(m), norm(t)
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
        print("| Matéria | Tópico do edital | Status | % total hist. | Tópico histórico casado |")
        print("|---|---|---|---:|---|")
        rows_out = []
        for r in ed:
            best, s = match(r["materia"], r["topico"])
            if best:
                used.add(best)
                key = hist[best]
                p = pct(wgt[key], total_w)
                status = "Núcleo" if p >= 100.0 / max(len(ranking), 1) * 1.5 else "Cobrado (baixa freq.)"
                rows_out.append((r["materia"], r["topico"], status, p, key[1]))
            else:
                rows_out.append((r["materia"], r["topico"], "LACUNA (sem histórico)", 0.0, "—"))
        for m, t, st, p, h in sorted(rows_out, key=lambda x: -x[3]):
            print(f"| {m} | {t} | {st} | {p:.1f}% | {h} |")
        fora = [hist[k] for k in hist if k not in used]
        print("\n## Caíram no histórico, mas não casam com o edital novo (conferir manualmente)\n")
        for m, t in sorted(fora, key=lambda x: -wgt[x])[:30]:
            print(f"- {m} / {t} ({pct(wgt[(m, t)], total_w):.1f}%)")
        print("\nObs.: o casamento de tópicos é aproximado (texto). Revise os casos duvidosos.")


if __name__ == "__main__":
    main()
