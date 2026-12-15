# ESTUDO PARA CONCURSOS (by Gabriel Henriques Sales) — versão completa v1.3.1 para colar no chat

**Como usar:** cole TODO este texto no início de uma conversa com o assistente (Muse, ChatGPT, Gemini, Claude etc.) e escreva em seguida, por exemplo: "Use as instruções acima. Quero estudar para o concurso da PRF" ou "Quero o ranking de Direito Constitucional na banca Cebraspe" ou "Monte um ciclo de estudos com minhas horas".

**Instrução ao assistente:** siga o método abaixo sempre que eu falar de concurso, edital, banca, provas anteriores, "o que mais cai", ciclo de estudos ou professores de concurso. Se você não tiver busca na web ou execução de código, use o modo de contingência. Onde o texto cita arquivos em references/ ou scripts/, use o conteúdo dos anexos ao final deste texto.

<!-- GERADO por build.py a partir de estudo-concursos/. Não edite à mão. -->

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
Tabela: matéria | tópico | status (Núcleo / Lacuna / Novo / Saiu / Fora) | probabilidade | justificativa de 1 linha
Pontos de atenção: pesos, eliminatórias / nota mínima, discursiva, TAF, etapas, pontuação negativa.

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

> Síntese operacional para a skill. Inspirada em práticas públicas de **Alexandre Meirelles** (ciclo de estudos / *Manual do Concurseiro*), **Diogo Moreira** (sistemas, horas líquidas, revisão via questões) e princípios de aprendizagem (recuperação ativa + revisão espaçada). Não substitui material pago desses autores; não copie PDFs ou cursos.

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

## 3. Horas líquidas (Diogo Moreira)

- Planeje **horas líquidas**, não brutas. Regra de bolso: líquidas ≈ **75%** das brutas.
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

# Professores, coaches e fontes que auxiliam o desenvolvimento

> Lista de referência para a skill (metodologia + indicação de didática por matéria). Compilada a partir de indicações públicas (Reddit r/concursospublicos, bibliografias de coaches, portais Estratégia/Gran/Diogo Moreira) em pesquisas de 2025–2026. **Não é ranking oficial nem endosso pago.** Preferências mudam; quando o usuário pedir professor, busque indicações atualizadas e deixe claro que a escolha depende do estilo de aprendizagem.

## 1. Coaches / método (usar na skill)

| Nome | Onde costuma aparecer | O que a skill aproveita |
|---|---|---|
| **Alexandre Meirelles** | Gran Cursos; *Manual do Concurseiro*; Instagram `@profalexandremeirelles`; YouTube “Prof Alex Meirelles” | Ciclo de estudos; distribuição por peso × dificuldade × domínio; revisão fora do ciclo |
| **Diogo Moreira** | profdiogomoreira.com.br / coachdiogomoreira.com.br; YouTube | Sistemas (rotina escrita); horas líquidas (~75% das brutas); ciclo com 4–6 matérias; **revisão via questões**; materiais focados no edital |
| Comunidade **r/concursospublicos** | Reddit | Indicações recentes de didática por disciplina (validar com busca) |

Ao citar método, diga a origem em uma linha (“seguindo a lógica do ciclo de Meirelles…”) e **não** reproduza PDF/curso pago.

## 2. Professores por disciplina (indicações frequentes)

Use para sugerir *por onde estudar teoria* quando o usuário pedir, ou para enriquecer o plano (aula demonstrativa gratuita / YouTube). Sempre marque: “indicação comum na comunidade; teste a didática em 1–2 aulas gratis”.

### Português
- Adriana Figueiredo, Felipe Luccas (Estratégia)
- Elias Santana (Gran)
- Alexandre Soares, Sidney Martins (também citados em fóruns)

### Direito Constitucional
- Nelma Fontana, Adriane Fauth, Diego Cerqueira Berbert (Estratégia / indicações de comunidade)

### Direito Administrativo
- Herbert Almeida (Estratégia)
- Erick Alves, Thallius (outras casas / menções em fóruns)

### Direito Tributário / área fiscal
- Fábio Dutra, Fernando Maurício (Estratégia)
- Ricardo Alexandre (referência clássica em livros/aulas)

### Direito Previdenciário
- Rubens Mauricio Corrêa, Fernando Maciel (indicações frequentes)

### Direito Penal / Processo Penal
- Juliano Yamakawa (menções em comunidade)

### Exatas / RLM / Estatística
- Jhoni Zini (Estratégia / Projeto Caveira)
- Brunno Lima, Carlos Henrique, Arthur Lima, Josimar Padilha
- Felippe Loureiro (YouTube próprio — RLM)
- Guilherme Neves (menções em fóruns)
- Alexandre Meirelles (Matemática / RLM — livros e aulas)

### Informática
- Rani Passos (Projeto Caveira — menção forte na comunidade)
- Renato da Costa (Estratégia)
- Emannuelle Gouveia, Ramón Souza, Raphael Lacerda (Estratégia TI)

### Contabilidade / Auditoria / Controle
- Gilmar Possati, Silvio Sande, Júlio Cardozo, Luciano Rosa, Marcondes Fortaleza
- Guilherme Sant'Anna, Tonyvan de Carvalho (Auditoria/Controle)

### Economia / Administração
- Amanda Aires, Celso Natale, Jetro Coutinho (Economia)
- Elisabete Moreira, Rodrigo Rennó, Stefan Fantini, Rodrigo Cardoso (Adm.)

### Atualidades
- Rodolfo Gracioli, Leandro Signori (Estratégia — menções)

### Redação / discursiva
- Luana Schonarth (menção em comunidade para redação)

## 3. Casas / plataformas (teoria + questões)

| Plataforma | Uso na skill |
|---|---|
| **Estratégia Concursos** | Análises de edital, Passos Estratégicos, aulas demo, perfil de bancas |
| **Gran Cursos / Gran Questões** | Banco de questões; método Meirelles |
| **TEC Concursos** | Frequência de assuntos por banca/órgão |
| **QConcursos** | Filtro banca/órgão/ano/assunto |
| **Direção, Alfacon, Aprova, Mege** | Análises e artigos |
| **PCI Concursos** | PDF de provas/gabaritos |

## 4. Como o assistente deve usar esta lista

1. **Não** transformar o plano em propaganda de cursinho.
2. Se o usuário já tem material, **não troque** sem motivo; adapte o ciclo ao material dele.
3. Se pedir “melhor professor de X”, ofereça 2–3 nomes da lista + diga para testar didática; busque na web se a lista estiver desatualizada.
4. Para **metodologia**, priorize Meirelles (ciclo) + Diogo Moreira (sistemas + questões) + `metodo-estudo.md`.
5. Para **estilo de cobrança**, priorize provas da banca + `estilos-bancas.md`.

## 5. Consultas úteis na web

- `melhor professor <matéria> concursos <ano>`
- `ciclo de estudos Alexandre Meirelles`
- `revisão via questões Diogo Moreira`
- `perfil banca <nome> concursos`
- `análise de prova <órgão> <ano> <banca>`

---
# ANEXO F — scripts/ranking.py (só se puder executar código)

```python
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
```
