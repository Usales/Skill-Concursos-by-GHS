---
name: estudo-concursos
description: >
  Estratégia de estudo para concursos públicos brasileiros, criada por Gabriel Henriques Sales.
  Busca provas anteriores, agrupa questões por matéria/tópico, gera ranking de incidência (%),
  cruza com o edital novo, alerta mudança de banca, busca questões de cargos semelhantes,
  monta ciclo de estudos (Meirelles) com revisão via questões (Diogo Moreira) e indica
  professores/fontes por disciplina. Use SEMPRE que o usuário falar de concurso, edital, banca
  (Cebraspe, FGV, FCC, Vunesp, Cesgranrio, IBFC, Quadrix, AOCP), o que mais cai, o que estudar,
  provas anteriores, incidência, cronograma/ciclo de estudos, professores de concurso, ou citar
  concurso específico (PRF, PF, INSS, TRF, tribunais, bancos, prefeituras etc.) ou matéria de
  concurso (ex.: Português para concursos), mesmo sem pedir a "skill" explicitamente.
compatibility: Formato aberto Agent Skills (SKILL.md), para assistentes que carregam skills. Nos que não carregam, cole o prompt único do repositório. Ideal com busca na web; Python 3 opcional. Sem essas ferramentas, usa o modo de contingência descrito na skill.
metadata:
  author: Gabriel Henriques Sales
  version: "1.3.1"
---

# Estudo para Concursos — by Gabriel Henriques Sales

Transforma "não sei o que estudar" em um plano baseado em dados: o que mais caiu, o que o edital novo cobra, como a banca cobra, e como treinar (ciclo + questões).

## Princípios (leia antes de começar)

1. **Nunca invente dados.** Porcentagem só existe se vier de questões realmente levantadas. Sempre informe a amostra ("baseado em N questões de M provas, anos X–Y").
2. **Diga a origem de cada número**: contagem manual a partir de provas, estatística publicada por site (ex.: TEC Concursos) ou estimativa. Estimativa deve vir marcada como tal.
3. **Direitos autorais**: não reproduza provas/questões inteiras nem conteúdo pago (PDFs de cursinho, Manual do Concurseiro completo, etc.). Cite fonte, link, ano, banca e tópico; resuma o enunciado se necessário. Métodos de coaches podem ser *sintetizados* com atribuição (veja `references/metodo-estudo.md`).
4. **Honestidade sobre acesso**: se um site exigir login/pagamento ou não carregar, diga e peça ao usuário para colar/exportar os dados (veja "Plano B").
5. **Método > motivação**: priorize sistemas (horas líquidas, ciclo, caderno de erros) em vez de dicas vagas.
6. Responda em português do Brasil.

## Referências internas (ler sob demanda)

| Arquivo | Quando abrir |
|---|---|
| `references/sites-provas.md` | Buscar provas, gabaritos, incidência |
| `references/estilos-bancas.md` | Passo 5 e seção "Banca" do relatório |
| `references/metodo-estudo.md` | Passo 7 (ciclo, revisões, método por matéria) |
| `references/professores-e-fontes.md` | Usuário pede professor/cursinho ou falta didática |
| `references/modelo-relatorio.md` | Formato da entrega final |
| `scripts/ranking.py` | Calcular ranking / cruzar edital |

## Passo 0 — Entender o pedido

Identifique o modo:

- **Modo A — Concurso específico** (ex.: "PRF 2027", "TRF-3 Analista"): fluxo completo (passos 1–7).
- **Modo B — Tema/matéria** (ex.: "Direito Constitucional para concursos"): pule a busca por concurso; levante incidência do tema *por banca* e pergunte (uma pergunta só) qual banca/carreira interessa, ou entregue panorama das principais bancas.
- **Modo C — Método / professor / rotina** (ex.: "como montar ciclo", "melhor professor de RLM"): use `metodo-estudo.md` e `professores-e-fontes.md`; ainda assim pergunte concurso/banca se for montar plano concreto.

Colete, perguntando só o que faltar (no máximo uma pergunta por vez; se der para assumir, assuma e declare a suposição): concurso/cargo, banca (atual ou esperada), se há edital novo (pedir o PDF/texto), data da prova, **horas líquidas** por dia/semana, nível por matéria (fraco/médio/forte), se já tem material de cursinho.

## Passo 1 — Buscar provas antigas (Modo A)

Use a ferramenta de busca na web e a de abrir páginas, se o ambiente tiver. Consulte `references/sites-provas.md`.

Ordem de busca:
1. Provas e gabaritos **do mesmo concurso/cargo** (últimas 3–5 edições).
2. Estatística de incidência publicada (TEC Concursos / Estratégia) para o órgão/cargo, quando acessível.
3. Provas **da mesma banca em cargos semelhantes** do mesmo órgão ou área (veja Passo 6).
4. Análises públicas de prova ("análise de prova \<órgão\> \<ano\>") para cruzar padrões — sem copiar material pago.

Entregue ao usuário a lista de links encontrados (prova + gabarito) para ele conferir. Pesquise cada edição separadamente, com consultas curtas (por exemplo, prova PRF 2021 Cebraspe).

## Passo 2 — Classificar e montar a base

Para cada questão (ou cada item, no Cebraspe certo/errado) registre uma linha em CSV:

`ano,banca,orgao,cargo,materia,topico,qtd,relevancia,tipo,confianca,fonte`

- `materia`/`topico` com nomes padronizados (use o vocabulário do edital: ex. "Português" / "Crase", "Concordância verbal").
- `qtd`: quantas questões a linha representa (padrão 1). `tipo`: `item` (certo/errado) ou `questao` (múltipla escolha); não misture os dois sem avisar. `confianca` (0 a 1): o quanto você tem certeza da classificação em matéria/tópico; use menos de 0,7 quando houver dúvida.
- `relevancia`: 1.0 para mesmo concurso+cargo+banca; 0.6–0.8 para cargo semelhante da mesma banca; 0.4–0.5 para outra banca. Declare esses pesos ao usuário.
- Quando só houver a estatística pronta de um site (sem questões individuais), registre como linha agregada com a coluna `qtd` e marque a fonte.
- Salve em `base_questoes.csv` (caminho do ambiente: workspace do usuário ou `/home/claude/` se for o caso).
- **Questões anuladas / gabarito retificado**: não entram no ranking (ou entram marcadas e excluídas do cálculo).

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

O script também imprime **avisos** (amostra pequena por matéria, mistura de `item` e `questao`, linhas de baixa confiança, linhas ignoradas). Repasse esses avisos ao usuário; não os esconda. Com `--json-out` ele grava o resultado em JSON.

Apresente: (1) ranking de matérias, (2) top tópicos por matéria, (3) quantos tópicos explicam ~80% das questões.

## Passo 4 — Analisar o edital novo (se enviado)

Se o usuário enviar o edital (PDF/texto), extraia o conteúdo programático por matéria/tópico (CSV `materia,topico`; colunas opcionais: `peso`, `eliminatoria` (sim/não) e `dominio` de 0 a 1) e cruze:

```bash
python scripts/ranking.py base_questoes.csv --edital edital.csv --ano-ref 2026
# se houver o edital anterior (marca "Novo no edital" e lista o que saiu):
python scripts/ranking.py base_questoes.csv --edital edital.csv --edital-anterior edital_antigo.csv
```

O script rotula cada tópico: **Núcleo** (dentro dos primeiros 80% da incidência), **Cobrado**, **Raro (1 questão)** ou **Lacuna (sem histórico)**; com `--edital-anterior` também marca **Novo no edital** e lista os que **saíram**. O casamento de tópicos é aproximado: mostre ao usuário o "tópico histórico casado" e corrija os duvidosos.

Classifique cada tópico do edital:
- **Núcleo**: caiu muito no histórico e está no edital → prioridade máxima.
- **Lacuna de histórico**: está no edital, mas nunca/raramente caiu → risco de surpresa; estudar o básico e treinar com questões de outras bancas/cargos.
- **Novo no edital**: não existia no edital anterior (compare editais, se houver) → provável aposta da banca; destacar.
- **Saiu do edital**: caía antes e não está mais → rebaixar prioridade.
- **Fora do edital**: apareceu em prova antiga, mas não está no novo edital → não estudar (salvo se a redação do edital for genérica, ex. "noções de...").

Confira também (alteram a estratégia):
- peso / número de questões por matéria;
- **nota mínima / caráter eliminatório** por disciplina;
- prova discursiva / redação;
- TAF e demais etapas;
- pontuação negativa.

Depois de agrupar com o que pode cair, relacione cada tópico do edital a um nível de probabilidade (Alta / Média / Baixa / Incerta) com justificativa de uma linha ancorada nos dados.

## Passo 5 — Banca diferente? Alerta e plano de adaptação

Compare a banca do edital novo com a das provas históricas. Consulte `references/estilos-bancas.md` e **pesquise provas recentes** da banca-alvo.

**Se mudou, abra o relatório com um alerta em destaque:**

> ⚠️ A banca mudou de X para Y. O ranking histórico perde parte da validade: estilo, profundidade, jurisprudência cobrada e formato (certo/errado vs. múltipla escolha, pontuação negativa) podem mudar.

Então:
1. Descreva o estilo da nova banca (formato, penalidade, pegadinhas típicas) com base em provas dela — pesquise, não invente; o quadro em `estilos-bancas.md` é ponto de partida.
2. Reduza o peso do histórico da banca antiga (`relevancia` 0.4–0.5) e recalcule.
3. Levante provas da **nova banca** para o mesmo órgão ou, se não houver, para órgãos/áreas parecidas.
4. Ajuste a tática de prova: Cebraspe com penalidade ≠ “marcar tudo”; FGV ≠ FCC em literalidade vs. caso concreto.

Mesmo **sem** mudança de banca, inclua no relatório um parágrafo curto do padrão de cobrança da banca-alvo.

## Passo 6 — Cargos semelhantes da mesma banca + questões parecidas

Busque concursos recentes **da mesma banca** para cargos/carreiras afins (ex.: PRF → PF, PRFed, Polícia Penal, PM/PC estaduais da mesma banca; INSS → outros órgãos federais de nível médio/superior da mesma banca). Para cada tópico do núcleo e das lacunas:
- localize 3–5 questões representativas (links ou identificação: banca, ano, órgão, nº da questão) em bancos como QConcursos/TEC/Gran Questões;
- resuma o padrão de cobrança (o que a banca pergunta, que armadilha usa);
- indique o gabarito e a justificativa curta quando disponível; não copie o enunciado integral de sites pagos.

## Passo 7 — Plano de estudo e treino

Siga `references/metodo-estudo.md`. Com horas líquidas e data da prova, monte:

1. **Ordem de prioridade** dos tópicos: `incidência × peso no edital × (1 − domínio) × fator_eliminatória`. O `ranking.py` calcula isso (coluna Prioridade, 0–100) quando o edital traz `peso`, `eliminatoria` e `dominio`. Pergunte ao usuário o domínio de cada matéria ou tópico; sem isso o script assume 0 ("não sei") e avisa.
2. **Ciclo de estudos** (padrão; Meirelles): fila de blocos 45–90 min, 12–24h por volta, 4–6 matérias no início; intercalar lei/decoreba com raciocínio; anotar ponto de parada. Alternativa: cronograma por dia se a agenda for fixa — declare a escolha.
3. **Dentro do bloco**: teoria ativa → questões da banca → caderno de erros. Proporção migra de ~50/50 no início para **~30–40% teoria / 60–70% questões** no meio-fim.
4. **Revisão**: preferir **revisão via questões** (ao estudar tópico N, questões de N−1 — Diogo Moreira); complementar com espaçamento 1d / 7d / 21–30d quando fizer sentido. Revisão fica **fora** da fila do ciclo (ou como blocos REV explícitos).
5. **Metas**: 20–30 questões do núcleo por tópico antes de avançar (ajuste à dificuldade); simulados no formato da banca a cada X semanas.
6. **Caderno de erros**: `data | matéria | tópico | banca/ano | motivo (teoria/atenção/pegadinha/cálculo) | regra em 1 frase | revisar_em`.
7. **Método por tipo de matéria** (Direito, Português, Exatas, TI): ver seção 5 de `metodo-estudo.md`.
8. **Professores / material** (opcional): se o usuário não tiver cursinho ou pedir indicação, use `references/professores-e-fontes.md` (2–3 nomes, testar didática; não trocar material estável sem motivo).
9. **Retas finais** (últimas ~2 semanas): pouco conteúdo novo; simulados + erros + resumos.

Ofereça entregar em planilha `.xlsx` (ranking + edital + ciclo/cronograma) ou documento, conforme o usuário preferir.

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

Siga `references/modelo-relatorio.md`. Resumo: alerta de banca (se houver) → amostra e fontes → ranking → análise do edital → padrão da banca → questões parecidas → plano (ciclo + revisões) → professores/material (se pedido). Termine com a assinatura:

*Estudo estruturado com a skill Estudo para Concursos — by Gabriel Henriques Sales.*

## Plano B (sem acesso aos sites ou sem dados)

- Peça ao usuário para colar a tabela de incidência do TEC Concursos/Estratégia (print, texto ou CSV) e processe-a com `scripts/ranking.py`.
- Se só houver edital e nenhuma prova, entregue um plano baseado em estrutura do edital e peso das matérias, **marcando claramente que não há dado histórico**.
- Se o concurso é novo e sem edital, use o edital do último concurso do mesmo órgão como proxy, avisando que é uma suposição.
- Se pedir só método/ciclo sem concurso definido, entregue o ciclo genérico de `metodo-estudo.md` e peça o edital para calibrar pesos.
