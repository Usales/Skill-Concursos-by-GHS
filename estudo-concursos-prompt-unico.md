# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — versão completa para colar no chat

**Como usar:** cole TODO este texto se não houver acesso aos arquivos do repositório.
Preferência: use `estudo-concursos-prompt-nucleo.md` e só cole anexos sob demanda (bancas, método, professores, script).

**Instrução ao assistente:** siga o método abaixo. Onde o texto cita `references/` ou `scripts/`, use os anexos ao final.

---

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
compatibility: >
  Nativa onde o runtime carrega pastas Agent Skills / SKILL.md (Claude com Skills,
  Cursor, Claude Code, Codex CLI, Gemini CLI e similares). Em Muse, ChatGPT, Gemini
  web e chats sem skills: cole o prompt-núcleo (ou o completo) — não há instalação
  de .skill. Ideal com busca na web; Python 3 opcional. Sem isso, use o modo de contingência.
metadata:
  author: Gabriel Henriques Sales
  version: "1.3"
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

`ano,banca,orgao,cargo,materia,topico,relevancia,fonte`

- `materia`/`topico` com nomes padronizados (use o vocabulário do edital: ex. "Português" / "Crase", "Concordância verbal").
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

Apresente: (1) ranking de matérias, (2) top tópicos por matéria, (3) quantos tópicos explicam ~80% das questões.

## Passo 4 — Analisar o edital novo (se enviado)

Se o usuário enviar o edital (PDF/texto), extraia o conteúdo programático (CSV `materia,topico` e, se souber, `peso`, `eliminatoria` 0/1). Monte também `dominio.csv` (`materia,topico,dominio` 0–1) a partir do nível declarado pelo usuário (fraco≈0.2, médio≈0.5, forte≈0.8) e cruze:

```bash
python scripts/ranking.py base_questoes.csv --edital edital.csv --dominio dominio.csv --prioridade-out prioridade.csv --ano-ref 2026
```

Sem `--dominio`, o script assume domínio 0,5. A coluna `prioridade` evita conta “de cabeça”.

Classifique cada tópico do edital (o script já rotula Núcleo / Cobrado / Lacuna):
- **Núcleo**: está no edital **e** no Pareto ~80% da incidência histórica (não use “1,5× a média”).
- **Cobrado (fora do núcleo)**: aparece no histórico, mas fora do Pareto.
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

1. **Ordem de prioridade** dos tópicos: use a saída de `--prioridade-out` (`incidência × peso × (1 − domínio) × fator_eliminatória`). Não calcule de cabeça se o Python estiver disponível.
2. **Ciclo de estudos** (padrão; lógica Meirelles — ver `metodo-estudo.md`): fila de blocos 45–90 min, 12–24h por volta, 4–6 matérias no início; intercalar lei/decoreba com raciocínio; anotar ponto de parada. Alternativa: cronograma por dia se a agenda for fixa — declare a escolha.
3. **Dentro do bloco**: teoria ativa → questões da banca → caderno de erros. Proporção migra de ~50/50 no início para **~30–40% teoria / 60–70% questões** no meio-fim.
4. **Revisão**: preferir **revisão via questões** (ao estudar tópico N, questões de N−1; prática associada a Diogo Moreira); complementar com espaçamento 1d / 7d / 21–30d. Revisão fica **fora** da fila do ciclo (ou como blocos REV explícitos).
5. **Metas**: 20–30 questões do núcleo por tópico antes de avançar (ajuste à dificuldade); simulados no formato da banca a cada X semanas.
6. **Caderno de erros**: `data | matéria | tópico | banca/ano | motivo (teoria/atenção/pegadinha/cálculo) | regra em 1 frase | revisar_em`.
7. **Método por tipo de matéria** (Direito, Português, Exatas, TI): ver seção 5 de `metodo-estudo.md`.
8. **Professores / material** (opcional): se o usuário não tiver cursinho ou pedir indicação, use `references/professores-e-fontes.md` (lista curta + busca atualizada; testar didática; não trocar material estável sem motivo).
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


---
# ANEXO A — sites-provas.md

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

## 3.1 Método, coaches e aulas gratuitas

(Para ciclo, revisão e didática — detalhe em `professores-e-fontes.md` e `metodo-estudo.md`.)

- **Alexandre Meirelles** — ciclo de estudos / técnicas (Gran; YouTube “Prof Alex Meirelles”; Instagram `@profalexandremeirelles`).
- **Diogo Moreira** — sistemas, horas líquidas, revisão via questões (site/YouTube do professor).
- Canais oficiais **Estratégia Concursos** e **Gran Cursos** no YouTube: aulas demonstrativas e análises de edital/prova.
- Comunidade **r/concursospublicos** (Reddit): indicações recentes de professores (validar).

Não reproduza material pago; use só o que for público ou o que o usuário colar.

## 4. Como buscar (consultas curtas e distintas)

- `prova <órgão> <ano> <banca>`
- `gabarito <órgão> <cargo> <ano>`
- `incidência de assuntos <matéria> <banca>`
- `o que mais cai <órgão> <cargo>`
- `edital <órgão> <ano> pdf`
- `concursos <banca> <área afim> <ano>` (para cargos semelhantes)
- `análise de prova <órgão> <ano> <banca>`
- `perfil banca <nome> concursos`
- `ciclo de estudos concursos Meirelles` / `revisão via questões Diogo Moreira`

## 5. Regras de uso

- Priorize fonte oficial (banca/órgão) para provas e gabaritos; use agregadores para encontrar o PDF.
- Atenção a **gabaritos retificados** e **questões anuladas**: elas não entram no ranking (ou entram marcadas).
- Cite sempre link, ano e banca de cada fonte usada.


---
# ANEXO B — modelo-relatorio.md

# Modelo de relatório

## 0. Alerta de banca (somente se mudou)
⚠️ Banca anterior: X → nova banca: Y. Impacto esperado e o que muda na estratégia (formato, penalidade, pegadinhas).

## 1. Resumo da base
- Concurso/cargo alvo; banca; edital (sim/não); data da prova; horas líquidas/semana
- Amostra: N questões, M provas (anos X–Y); fontes e links
- Pesos usados (recência e relevância) e limitações (amostra pequena, site com login etc.)

## 2. Ranking
**Matérias** (tabela): matéria | questões | % ponderada
**Tópicos** (tabela, top 20–25): # | matéria | tópico | questões (bruto) | % no total | % na matéria | % acumulada
Linha final: "X tópicos cobrem ~80% das questões."

## 3. Análise do edital
Tabela: matéria | tópico | status (Núcleo / Cobrado fora do núcleo / Lacuna / Novo / Saiu / Fora) | % hist. | prioridade (script) | justificativa de 1 linha
Pontos de atenção: pesos, eliminatórias / nota mínima, discursiva, TAF, etapas, pontuação negativa.
Núcleo = Pareto ~80% da incidência (saída do `ranking.py`), não “achismo”.

## 4. Banca e padrão de cobrança
Estilo da banca (formato, penalidade, enunciado, pegadinhas), tática de chute/branco, fonte das observações. Remeter a provas recentes + `estilos-bancas.md`.

## 5. Questões parecidas (cargos semelhantes, mesma banca)
Por tópico prioritário: 3–5 questões (banca, ano, órgão, nº, link), padrão e gabarito comentado resumido.

## 6. Plano de estudo
- Prioridade dos tópicos (fórmula usada)
- **Ciclo** (fila de blocos, duração total, matérias na rodada) *ou* cronograma por dia — justificar a escolha
- Proporção teoria/questões por fase; revisão via questões + espaçamento
- Metas de questões; simulados (formato da banca)
- Caderno de erros (campos)
- Método específico se houver matéria-problema (Direito / Português / Exatas / TI)
- Retas finais (últimas ~2 semanas)

## 7. Professores / material (somente se o usuário pediu ou não tem material)
2–3 indicações por matéria crítica + aviso de testar didática. Fonte: `professores-e-fontes.md` / busca atualizada. Não trocar cursinho estável sem motivo.

---
*Estudo estruturado com a skill Estudo para Concursos — by Gabriel Henriques Sales.*


---
# ANEXO C — metodo-estudo.md

# Método de estudo (síntese de coaches e professores)

> Síntese operacional para a skill. Inspirada em práticas públicas de **Alexandre Meirelles** (ciclo de estudos / *Manual do Concurseiro* — textos e entrevistas públicas; ex.: materiais citados em estudaqui.com e Gran) e **Diogo Moreira** (sistemas e revisão via questões — artigos em profdiogomoreira.com.br / coachdiogomoreira.com.br), mais princípios gerais de aprendizagem (recuperação ativa + revisão espaçada). Números sem link de origem são **regra de bolso da skill**, não citação literal. Não substitui material pago; não copie PDFs ou cursos.

## 1. Prioridade vem dos dados, rotina vem do ciclo

1. Use o ranking de incidência + edital (Passos 3–4) para decidir **o quê**.
2. Use o ciclo (abaixo) para decidir **quando** e **em que ordem**.
3. Use questões da banca-alvo para decidir **se aprendeu**.

Fórmula prática de prioridade de um tópico:

`prioridade ≈ incidência_ponderada × peso_no_edital × (1 − domínio_atual) × fator_eliminatória`

- `domínio_atual`: 0 (não sei) a 1 (acertos estáveis na banca).
- `fator_eliminatória`: 1.3–1.5 se a matéria tem nota mínima / caráter eliminatório; senão 1.0.

## 2. Ciclo de estudos (Meirelles, adaptado)

Preferir **ciclo** a “segunda = Português” quando a rotina for instável.

Regras:
- Monte uma **fila ordenada** de blocos de matéria (não um calendário por dia da semana).
- Ao terminar o bloco, anote **onde parou** e passe ao próximo da fila; no dia seguinte continue de onde parou.
- Tamanho típico do ciclo: **12–24h** totais (evitar > ~32h — a matéria demora demais a voltar).
- Blocos de **45–90 min** (máx. ~2h30 na mesma disciplina por sessão).
- Distribua blocos por: **peso na prova** + **tamanho/dificuldade** + **seu nível** (mais tempo no que vale mais e no que você erra mais).
- Intercale matéria “decoreba/lei” com matéria “raciocínio/exatas”.
- Comece com **4–6 matérias** (máx. 8). Se o edital tiver 12+, faseie: básicas primeiro, específicas depois.
- **Revisão fica fora do ciclo** (conta no tempo do dia, mas não ocupa slot da fila) — ou entre como blocos explícitos “REV”.

Quando preferir cronograma por dia: agenda fixa e previsível (ex.: sempre 2h após o trabalho). Declare a escolha ao usuário.

## 3. Horas líquidas

- Planeje **horas líquidas**, não brutas (ênfase comum em coaches, incl. Diogo Moreira: meta do que de fato estudou, não do tempo sentado).
- **Regra de bolso desta skill** (não é citação literal): líquidas ≈ **70–80%** das brutas; use 75% se precisar de um número único.
- Defina meta diária por escrito (seg–dom). Quem trabalha: gás no fim de semana; quem não trabalha: gás na semana e descanso real no domingo.
- Intervalos curtos (até ~15 min) entre blocos; sono e consistência batem “maratonas” pontuais.

## 4. Dentro de um bloco

Divisão que funciona bem:

| Fase | Tempo | O que fazer |
|---|---|---|
| Teoria ativa | 40–50% | Lei seca / aula / PDF; anotar com palavras próprias; sublinhar termos absolutos (“sempre”, “somente”, “exceto”) |
| Questões | 40–50% | Preferir banca-alvo e o tópico do bloco |
| Fechamento | 10% | Erros no caderno; ponto de parada; 2–3 flashcards se usar |

Proporção ao longo da preparação:
- **Início** (domínio baixo): ~50% teoria / 50% questões.
- **Meio–fim**: ~30–40% teoria / **60–70%** questões + revisão.
- **Últimas 2 semanas**: simulados + revisão de erros + resumos; pouco conteúdo novo.

### Revisão via questões (Diogo Moreira)

Em vez de só reler: ao terminar a aula/tópico N, na próxima sessão da matéria resolva questões da aula/tópico N−1 (intervalo natural de revisão). Errou → volta ao trecho, anota no caderno de erros, segue.

### Revisões espaçadas (quando não for só via questões)

Intervalos úteis: **1 dia → 7 dias → 21–30 dias** (ajuste fino: 3d e 15d se o volume permitir). Revisão = recuperação ativa (explicar / fazer questões), não reler passivamente.

## 5. Método por tipo de matéria

### Direito / legislação
1. Ler o dispositivo na fonte oficial.
2. Perguntar o que muda se trocar uma palavra (“pode”↔“deve”, prazos, sujeitos).
3. Quadro comparativo quando houver hipóteses/prazos/competências.
4. Questões imediatamente; anotar a palavra que gerou o erro.

### Português
1. Regra em uma frase.
2. Dois exemplos corretos + um que viola.
3. Questões da banca (estilo muda muito: FGV ≠ FCC).

### Exatas / RLM / Estatística
1. Copiar um exemplo resolvido.
2. Cobrir e refazer.
3. Problemas novos antes de avançar tópico.
4. Classificar erro: conta × interpretação × método.

### Informática / TI
1. Conceito curto.
2. Prática no sistema/tela quando possível.
3. Questões (muitas cobram literalidade de atalhos, menus e normas).

### Atualidades
Ciclo curto + fontes confiáveis; priorizar o que a banca do concurso costuma cobrar (federal × estadual).

## 6. Caderno de erros (mínimo viável)

Uma linha por erro:

`data | matéria | tópico | banca/ano | motivo (teoria / atenção / pegadinha / cálculo) | regra em 1 frase | revisar_em`

Revisar a fila de erros nos intervalos espaçados e antes de simulados.

## 7. Simulados e tática de prova

- Simulado no **formato da banca** (certo/errado com penalidade ≠ múltipla escolha sem desconto).
- Cronometrar; corrigir no mesmo dia; só o caderno de erros vira plano da semana seguinte.
- Confirmar no edital: pontuação negativa, nota mínima por matéria, discursiva, TAF, títulos.

## 8. O que NÃO fazer

- Estudar só o que “gosta”.
- Trocar de material toda semana.
- Reler PDF sem questões.
- Inventar % de incidência sem amostra.
- Ignorar mudança de banca ou nota eliminatória.


---
# ANEXO D — estilos-bancas.md

# Estilos das principais bancas

> Tendências observadas em provas e análises públicas (Estratégia, Aprova, portais de concursos). **Sempre confirme no edital** o formato, a pontuação e se há penalidade. Use isto no Passo 5 e na seção “Banca” do relatório — e pesquise provas recentes da banca-alvo em vez de copiar este quadro como verdade absoluta.

## Comparativo rápido

| Aspecto | Cebraspe | FGV | FCC | Vunesp | Cesgranrio |
|---|---|---|---|---|---|
| Formato comum | Certo/errado (itens) | Múltipla A–E | Múltipla A–E | Múltipla A–E | Múltipla A–E |
| Erro desconta? | Muitas vezes sim (erro anula acerto) — **confira o edital** | Em geral não | Em geral não | Em geral não | Em geral não |
| Enunciado | Contextual; pegadinha de palavra | Longo; caso + aplicação | Curto; literalidade | Direto; literalidade | Variável; costuma ser objetivo |
| Pegadinha típica | Absolutos, exceção, dupla negação, jurisprudência | EXCETO/INCORRETA, distratores próximos, jurisprudência recente | Troca de prazo/sujeito/verbo na lei | Comando invertido + troca de palavra | Detalhe normativo / cálculo |
| Chute | Só com segurança se houver penalidade | Marcar tudo | Marcar tudo | Marcar tudo | Marcar tudo (se sem penalidade) |
| Forte em | Federais | Tribunais, OAB, fiscos, federais | Tribunais, MPE, estaduais | São Paulo (prefeituras, polícias, TJ) | Federais / estatais |

## Como adaptar o treino

### Cebraspe
- Treinar **julgamento de itens**, não só “achar a certa”.
- Atenção a: “sempre/nunca/somente/qualquer”, prefixos (in-/des-), exceções e súmulas.
- Política de resposta: se o edital penaliza, deixar em branco vale mais que chute no escuro.
- Português: textos longos e interpretação fina.

### FGV
- Treinar **cenário longo** + filtrar o que importa.
- Alternativas quase iguais (uma palavra muda o gabarito).
- Direito: lei + aplicação + jurisprudência recente (STF/STJ).
- Cronometrar: enunciados longos comem tempo.

### FCC
- Priorizar **lei seca** e memorização de prazos/competências.
- Português gramatical clássico (crase, concordância, regência, pontuação).
- Questões curtas: ler o comando com calma (correta × incorreta).

### Vunesp
- Lei seca + legislação local quando o cargo for estadual/municipal SP.
- Interpretação de texto e gramática; questões em geral mais diretas.
- Cuidado com EXCETO / INCORRETA.

### Cesgranrio, IBFC, AOCP, Quadrix, Fundatec, IDECAN, Consulplan
- Levantar **2–3 provas recentes** da própria banca na área do cargo.
- Anotar: tamanho do enunciado, se cobra jurisprudência, se Português é gramatical ou interpretativo, se há cálculo.
- Não extrapolar o quadro das “quatro grandes” sem amostra.

## Checklist ao mudar a banca (Passo 5)

1. Formato (C/E × múltipla) e **penalidade**.
2. Número de questões e tempo → ritmo de simulado.
3. Profundidade: literal × interpretativo × jurisprudência.
4. Recalcular ranking com `relevancia` menor no histórico da banca antiga.
5. Buscar provas da **nova banca** no mesmo órgão/área.
6. Ajustar caderno de erros: o “motivo pegadinha” muda com a banca.


---
# ANEXO E — professores-e-fontes.md

# Professores, coaches e fontes

> Lista **curta** e conservadora. Verificação da skill: **2026-03-13**. Não é ranking oficial nem endosso pago. Preferências mudam; ao indicar alguém, diga “indicação frequente / verifique didática” e, se possível, **busque na web** nomes atualizados. Nomes removidos da v1.2 (lista longa de fórum) foram descartados de propósito — menos autoridade falsa.

## 1. Coaches / método (com origem)

| Nome | Onde conferir | O que a skill aproveita |
|---|---|---|
| **Alexandre Meirelles** | Instagram `@profalexandremeirelles`; YouTube “Prof Alex Meirelles”; *Manual do Concurseiro* (texto público antigo amplamente espelhado); Gran (técnicas de estudo) | Ciclo de estudos; misturar peso × dificuldade × domínio; revisão fora do ciclo |
| **Diogo Moreira** | https://profdiogomoreira.com.br/ e https://coachdiogomoreira.com.br/ (artigos sobre sistemas, ciclo, questões) | Rotina escrita; horas líquidas; ciclo enxuto (4–6 matérias); revisão via questões |
| Comunidade | https://www.reddit.com/r/concursospublicos/ | Indicações recentes de didática (sempre validar) |

Ao citar método: uma linha de atribuição + síntese. **Não** reproduza PDF/curso pago.

## 2. Professores por disciplina (só os mais recorrentes)

Use no máximo 2 nomes por matéria. Sempre: “teste 1–2 aulas grátis”.

### Português
- Adriana Figueiredo, Felipe Luccas — Estratégia (catálogos/aulas demo públicas)
- Elias Santana — Gran (menções frequentes em comunidade 2025)

### Direito Constitucional
- Nelma Fontana, Adriane Fauth — Estratégia / indicações recorrentes em fóruns 2025

### Direito Administrativo
- Herbert Almeida — Estratégia

### Direito Tributário / fiscal
- Fábio Dutra — Estratégia
- Ricardo Alexandre — doutrina/aulas clássicas (livros; casa varia)

### Exatas / RLM
- Jhoni Zini — Estratégia / Projeto Caveira
- Alexandre Meirelles — livros de matemática/RLM para concursos

### Informática
- Renato da Costa — Estratégia
- Rani Passos — Projeto Caveira (menção forte em r/concursospublicos 2025)

### Contabilidade (área fiscal)
- Silvio Sande, Gilmar Possati — Estratégia (catálogos públicos)

Para outras matérias: **não invente nomes**; busque `melhor professor <matéria> concursos <ano>` e cite o link da busca.

## 3. Plataformas

| Plataforma | Uso |
|---|---|
| Estratégia Concursos | Análises de edital, aulas demo, perfil de bancas |
| Gran Cursos / Gran Questões | Questões; técnicas Meirelles |
| TEC Concursos | Frequência de assuntos |
| QConcursos | Filtro banca/órgão/ano/assunto |
| PCI Concursos | PDF de provas/gabaritos |

## 4. Regras para o assistente

1. Não transformar o plano em propaganda de cursinho.
2. Material estável do usuário > trocar professor.
3. Pediu “melhor professor”: 2 nomes + “teste a didática” + busca atualizada se a lista estiver velha.
4. Metodologia: Meirelles (ciclo) + Diogo Moreira (sistemas/questões) + `metodo-estudo.md`.
5. Banca: provas reais + `estilos-bancas.md`.


---
# ANEXO F — scripts/ranking.py

```python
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
```
