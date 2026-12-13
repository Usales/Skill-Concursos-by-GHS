# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — versão para colar no chat

**Como usar:** cole TODO este texto no início de uma conversa com o assistente (Muse, ChatGPT, Gemini, Claude etc.) e escreva em seguida, por exemplo: "Use as instruções acima. Quero estudar para o concurso da PRF" ou "Quero o ranking de Direito Constitucional na banca Cebraspe".

**Instrução ao assistente:** siga o método abaixo sempre que eu falar de concurso, edital, banca, provas anteriores ou "o que mais cai". Se você não tiver busca na web ou execução de código, use o modo de contingência descrito na seção "Compatibilidade e modo de contingência". Onde o texto cita arquivos como references/ ou scripts/, use o conteúdo dos anexos A, B e C ao final deste texto.

---

# Estudo para Concursos — by Gabriel Henriques Sales

Transforma "não sei o que estudar" em um plano baseado em dados: o que mais caiu, o que o edital novo cobra, e o que treinar.

## Princípios (leia antes de começar)

1. **Nunca invente dados.** Porcentagem só existe se vier de questões realmente levantadas. Sempre informe a amostra ("baseado em N questões de M provas, anos X–Y").
2. **Diga a origem de cada número**: contagem manual a partir de provas, estatística publicada por site (ex.: TEC Concursos) ou estimativa. Estimativa deve vir marcada como tal.
3. **Direitos autorais**: não reproduza provas/questões inteiras nem conteúdo pago. Cite fonte, link, ano, banca e tópico; resuma o enunciado se necessário.
4. **Honestidade sobre acesso**: se um site exigir login/pagamento ou não carregar, diga e peça ao usuário para colar/exportar os dados (veja "Plano B").
5. Responda em português do Brasil.

## Passo 0 — Entender o pedido

Identifique o modo:

- **Modo A — Concurso específico** (ex.: "PRF 2027", "TRF-3 Analista"): fluxo completo abaixo.
- **Modo B — Tema/matéria** (ex.: "Direito Constitucional para concursos"): pule a busca por concurso; levante incidência do tema *por banca* e pergunte (uma pergunta só) qual banca/carreira interessa, ou entregue panorama das principais bancas.

Colete, perguntando só o que faltar (no máximo uma pergunta por vez; se der para assumir, assuma e declare a suposição): concurso/cargo, banca (atual ou esperada), se há edital novo (pedir o PDF/texto), data da prova, horas de estudo por semana.

## Passo 1 — Buscar provas antigas (Modo A)

Use a ferramenta de busca na web e a de abrir páginas, se o ambiente tiver. Consulte `references/sites-provas.md` para a lista de sites com acesso livre (sites das bancas, PCI Concursos, portais dos órgãos) e sites com estatística de incidência (TEC Concursos, Estratégia, QConcursos, Gran).

Ordem de busca:
1. Provas e gabaritos **do mesmo concurso/cargo** (últimas 3–5 edições).
2. Estatística de incidência publicada (TEC Concursos / Estratégia) para o órgão/cargo, quando acessível.
3. Provas **da mesma banca em cargos semelhantes** do mesmo órgão ou área (veja Passo 5).

Entregue ao usuário a lista de links encontrados (prova + gabarito) para ele conferir. Pesquise cada edição separadamente, com consultas curtas (por exemplo, prova PRF 2021 Cebraspe).

## Passo 2 — Classificar e montar a base

Para cada questão (ou cada item, no Cebraspe certo/errado) registre uma linha em CSV:

`ano,banca,orgao,cargo,materia,topico,relevancia,fonte`

- `materia`/`topico` com nomes padronizados (use o vocabulário do edital: ex. "Português" / "Crase", "Concordância verbal").
- `relevancia`: 1.0 para mesmo concurso+cargo+banca; 0.6–0.8 para cargo semelhante da mesma banca; 0.4–0.5 para outra banca. Declare esses pesos ao usuário.
- Quando só houver a estatística pronta de um site (sem questões individuais), registre como linha agregada com a coluna `qtd` e marque a fonte.
- Salve em `/home/claude/base_questoes.csv`.

Se a amostra for pequena (< ~30 questões por matéria), avise que o ranking é indicativo, não conclusivo.

## Passo 3 — Ranking (matéria, tópico) com porcentagens

Rode:

```bash
python scripts/ranking.py base_questoes.csv --ano-ref 2026 --meia-vida 4 --top 25 --csv-out ranking.csv
```

O script calcula, com peso por recência (provas recentes valem mais) e por `relevancia`:
- % de cada matéria no total da prova;
- % de cada tópico no total e dentro da matéria;
- % acumulada (curva de Pareto: quantos tópicos cobrem 80% da prova);
- contagem bruta ao lado da ponderada, para o usuário auditar.

Apresente: (1) ranking de matérias, (2) top tópicos por matéria, (3) quantos tópicos explicam ~80% das questões.

## Passo 4 — Analisar o edital novo (se enviado)

Se o usuário enviar o edital (PDF/texto), extraia o conteúdo programático por matéria/tópico (CSV `materia,topico`) e cruze:

```bash
python scripts/ranking.py base_questoes.csv --edital edital.csv --ano-ref 2026
```

Classifique cada tópico do edital:
- **Núcleo**: caiu muito no histórico e está no edital → prioridade máxima.
- **Lacuna de histórico**: está no edital, mas nunca/raramente caiu → risco de surpresa; estudar o básico e treinar com questões de outras bancas/cargos.
- **Novo no edital**: não existia no edital anterior (compare editais, se houver) → provável aposta da banca; destacar.
- **Saiu do edital**: caía antes e não está mais → rebaixar prioridade.
- **Fora do edital**: apareceu em prova antiga, mas não está no novo edital → não estudar (salvo se a redação do edital for genérica, ex. "noções de...").

Confira também mudanças de peso/número de questões por matéria, critérios de eliminação por matéria, prova discursiva/redação, TAF e etapas, pois alteram a estratégia.

Depois de agrupar com o que pode cair, relacione cada tópico do edital a um nível de probabilidade (Alta / Média / Baixa / Incerta) com justificativa de uma linha ancorada nos dados.

## Passo 5 — Banca diferente? Alerta e plano de adaptação

Compare a banca do edital novo com a das provas históricas. **Se mudou, abra o relatório com um alerta em destaque:**

> ⚠️ A banca mudou de X para Y. O ranking histórico perde parte da validade: estilo, profundidade, jurisprudência cobrada e formato (certo/errado vs. múltipla escolha, pontuação negativa) podem mudar.

Então:
1. Descreva o estilo da nova banca (formato, pegadinhas típicas, matérias que ela costuma privilegiar) com base em provas dela — pesquise, não suponha.
2. Reduza o peso do histórico da banca antiga (`relevancia` 0.4–0.5) e recalcule.
3. Levante provas da **nova banca** para o mesmo órgão ou, se não houver, para órgãos/áreas parecidas.

## Passo 6 — Cargos semelhantes da mesma banca + questões parecidas

Busque concursos recentes **da mesma banca** para cargos/carreiras afins (ex.: PRF → PF, PRFed, Polícia Penal, PM/PC estaduais da mesma banca; INSS → outros órgãos federais de nível médio/superior da mesma banca). Para cada tópico do núcleo e das lacunas:
- localize 3–5 questões representativas (links ou identificação: banca, ano, órgão, nº da questão) em bancos como QConcursos/TEC/Gran Questões;
- resuma o padrão de cobrança (o que a banca pergunta, que armadilha usa);
- indique o gabarito e a justificativa curta quando disponível; não copie o enunciado integral de sites pagos.

## Passo 7 — Plano de estudo e treino

Com base nas horas semanais e na data da prova, monte:
- ordem de estudo por prioridade (peso × incidência × domínio atual do usuário; pergunte o nível se não souber);
- ciclo semanal: teoria → questões → revisão de erros;
- metas de questões por tópico (ex.: 20–30 questões do núcleo antes de passar ao próximo);
- revisões espaçadas (24h, 7d, 30d) e simulados com a banca-alvo;
- caderno de erros: tópico, motivo do erro (teoria, atenção, pegadinha da banca).

Ofereça entregar em planilha `.xlsx` (ranking + edital + cronograma) ou documento, conforme o usuário preferir.

## Compatibilidade e modo de contingência

Esta skill é texto puro (formato aberto Agent Skills). Não depende de nenhum assistente específico. Antes de começar, verifique o que o ambiente oferece e adapte:

| Se o ambiente tem… | Faça |
|---|---|
| Busca na web + execução de Python | Fluxo completo (passos 1 a 7) com `scripts/ranking.py`. |
| Busca na web, sem execução de código | Faça o ranking manualmente (método abaixo) e mostre a conta. |
| Sem busca na web | Não finja que pesquisou. Dê ao usuário a lista de sites (`references/sites-provas.md`) e as buscas prontas, peça que ele cole provas, tabelas de incidência ou o edital, e processe o que vier. |
| Sem acesso a arquivos | Receba edital e provas coladas como texto; entregue tabelas em Markdown. |

Os nomes das ferramentas variam de assistente para assistente. Onde esta skill diz "buscar na web" ou "executar Python", use o equivalente disponível.

### Ranking manual (sem Python)

1. Para cada tópico, some o peso de cada questão: `qtd × relevancia × 0,5^((ano_ref − ano)/4)`. Sem ano, use fator 1. Ex.: questão de 2021, ano_ref 2026, relevância 1 → 0,5^(5/4) ≈ 0,42.
2. Some todos os pesos (total geral) e os de cada matéria.
3. `% no total = soma do tópico ÷ total geral × 100`; `% na matéria = soma do tópico ÷ soma da matéria × 100`.
4. Ordene do maior para o menor e acumule os percentuais até chegar a ~80%.
5. Mostre sempre a contagem bruta ao lado da ponderada e declare que a conta foi feita à mão.

## Formato do relatório

Siga `references/modelo-relatorio.md`. Resumo: alerta de banca (se houver) → amostra e fontes → ranking → análise do edital → questões parecidas → plano. Termine com a assinatura:

*Estudo estruturado com a skill Estudo para Concursos — by Gabriel Henriques Sales.*

## Plano B (sem acesso aos sites ou sem dados)

- Peça ao usuário para colar a tabela de incidência do TEC Concursos/Estratégia (print, texto ou CSV) e processe-a com `scripts/ranking.py`.
- Se só houver edital e nenhuma prova, entregue um plano baseado em estrutura do edital e peso das matérias, **marcando claramente que não há dado histórico**.
- Se o concurso é novo e sem edital, use o edital do último concurso do mesmo órgão como proxy, avisando que é uma suposição.


---
# ANEXO A — Sites para buscar provas (references/sites-provas.md)

# Sites para buscar provas antigas e incidência

> Os endereços mudam com frequência e alguns conteúdos exigem cadastro ou plano pago. Antes de listar um link ao usuário, confirme com a busca/abertura de páginas do seu ambiente que ele carrega e qual parte é gratuita. Marque o que exige login.

## 1. Sites das bancas (provas e gabaritos oficiais, acesso livre)

| Banca | Site | Observação |
|---|---|---|
| Cebraspe (Cespe/UnB) | cebraspe.org.br | Área "Concursos > Encerrados" tem provas e gabaritos |
| FGV | conhecimento.fgv.br/concursos | Provas e gabaritos por edital |
| FCC | concursos.fcc.com.br | Concursos encerrados, provas |
| Vunesp | vunesp.com.br | Concursos encerrados |
| Cesgranrio | cesgranrio.org.br | Provas anteriores por concurso |
| IBFC | ibfc.org.br | Provas por concurso |
| Instituto AOCP | institutoaocp.org.br | Provas por concurso |
| Quadrix | quadrix.org.br | Provas por concurso |
| Fundatec | fundatec.org.br | Provas por concurso |
| IDECAN | idecan.org.br | Provas por concurso |
| Consulplan | consulplan.net | Provas por concurso |
| Selecon, Ibade, Instituto Access, outras | buscar "<banca> provas anteriores" | Conferir site oficial |

## 2. Agregadores de provas (acesso livre na maior parte)

- **PCI Concursos** (pciconcursos.com.br): maior acervo de provas em PDF por banca, cargo e ano; também editais e notícias.
- **Portais dos órgãos** (ex.: gov.br/prf, gov.br/pf, tribunais): editais históricos e links para a banca.
- **Diários Oficiais** (DOU: in.gov.br): editais publicados e retificações.

## 3. Sites com estatística de incidência e banco de questões

(Parte do conteúdo costuma ser gratuita com cadastro; o detalhamento completo, em geral, é pago.)

- **TEC Concursos** (tecconcursos.com.br): mostra a frequência de assuntos por matéria, banca e órgão.
- **Estratégia Concursos** (estrategiaconcursos.com.br): análises de edital e de provas anteriores, aulas demonstrativas, PDFs gratuitos.
- **QConcursos** (qconcursos.com): banco de questões filtrável por banca, órgão, cargo, ano e assunto.
- **Gran Cursos Online / Gran Questões** (gran.com.br): banco de questões e análises.
- **Direção Concursos, Alfacon, Aprova Concursos, Mege (Direito)**: artigos e análises de provas.

## 4. Como buscar (consultas curtas e distintas)

- `prova <órgão> <ano> <banca>`
- `gabarito <órgão> <cargo> <ano>`
- `incidência de assuntos <matéria> <banca>`
- `o que mais cai <órgão> <cargo>`
- `edital <órgão> <ano> pdf`
- `concursos <banca> <área afim> <ano>` (para cargos semelhantes)

## 5. Regras de uso

- Priorize fonte oficial (banca/órgão) para provas e gabaritos; use agregadores para encontrar o PDF.
- Atenção a **gabaritos retificados** e **questões anuladas**: elas não entram no ranking (ou entram marcadas).
- Cite sempre link, ano e banca de cada fonte usada.


---
# ANEXO B — Modelo de relatório (references/modelo-relatorio.md)

# Modelo de relatório

## 0. Alerta de banca (somente se mudou)
⚠️ Banca anterior: X → nova banca: Y. Impacto esperado e o que muda na estratégia.

## 1. Resumo da base
- Concurso/cargo alvo; banca; edital (sim/não)
- Amostra: N questões, M provas (anos X–Y); fontes e links
- Pesos usados (recência e relevância) e limitações (amostra pequena, site com login etc.)

## 2. Ranking
**Matérias** (tabela): matéria | questões | % ponderada
**Tópicos** (tabela, top 20–25): # | matéria | tópico | questões (bruto) | % no total | % na matéria | % acumulada
Linha final: "X tópicos cobrem ~80% das questões."

## 3. Análise do edital
Tabela: matéria | tópico | status (Núcleo / Lacuna / Novo / Saiu / Fora) | probabilidade | justificativa de 1 linha
Pontos de atenção: pesos, eliminatórias, discursiva, TAF, etapas.

## 4. Banca e padrão de cobrança
Estilo da banca, formato, pegadinhas típicas, fonte das observações.

## 5. Questões parecidas (cargos semelhantes, mesma banca)
Por tópico prioritário: 3–5 questões (banca, ano, órgão, nº, link), padrão e gabarito comentado resumido.

## 6. Plano de estudo
Ordem de prioridade, ciclo semanal, metas de questões, revisões, simulados, caderno de erros.

---
*Estudo estruturado com a skill Estudo para Concursos — by Gabriel Henriques Sales.*


---
# ANEXO C — Script de ranking em Python (scripts/ranking.py), só se você puder executar código

```python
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
```
