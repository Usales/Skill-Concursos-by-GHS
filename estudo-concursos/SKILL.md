---
name: estudo-concursos
description: Estratégia de estudo para concursos públicos brasileiros, criada por Gabriel Henriques Sales. Busca provas anteriores, agrupa as questões por matéria e tópico, gera ranking de incidência em porcentagem, cruza com o edital novo para achar lacunas, alerta quando a banca muda e busca questões parecidas de cargos semelhantes da mesma banca. Use SEMPRE que o usuário falar de concurso, edital, banca (Cebraspe, FGV, FCC, Vunesp, Cesgranrio, IBFC, Quadrix, AOCP), o que mais cai, o que estudar, provas anteriores, incidência de assuntos, cronograma de estudos para concurso, ou citar um concurso específico (PRF, PF, INSS, TRF, tribunais, bancos, prefeituras etc.) ou um tema/matéria de concurso (por exemplo, Português para concursos), mesmo que ele não peça a "skill" explicitamente.
compatibility: Funciona em qualquer assistente que leia SKILL.md (Claude, Muse, ChatGPT, Gemini, Cursor, Codex e outros). Ideal com busca na web; Python 3 opcional. Sem essas ferramentas, usa o modo de contingência descrito na skill.
metadata:
  author: Gabriel Henriques Sales
  version: "1.1"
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
