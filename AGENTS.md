# AGENTS.md — instruções para quem for evoluir este projeto (pessoas ou IA)

Projeto: **Estudo para Concursos** (skill no formato Agent Skills), de Gabriel Henriques Sales.
Objetivo: transformar "não sei o que estudar" em um plano baseado em dados reais: o que mais caiu, o que o edital novo cobra, como a banca cobra e como treinar.

O dono do projeto é o Gabriel. Decisões de produto, licença, quais assistentes suportar oficialmente e qualquer **dado real** de provas dependem dele: pergunte, não decida sozinho.

## Antes de qualquer mudança

1. Leia `estudo-concursos/SKILL.md` inteiro (principalmente os **Princípios**) e `docs/BACKLOG.md`.
2. Rode a suíte para saber o estado inicial:
   ```bash
   python build.py --check && python -m unittest discover -s tests
   ```

## Mapa do repositório

| Caminho | Papel |
|---|---|
| `estudo-concursos/SKILL.md` | Instruções principais (≤ 500 linhas; `description` ≤ 1024 caracteres) |
| `estudo-concursos/references/*.md` | Detalhes lidos só quando o passo pede (sites, modelo de relatório, método, bancas, professores) |
| `estudo-concursos/scripts/ranking.py` | Ranking de incidência e cruzamento com o edital (só biblioteca padrão, Python 3.11+) |
| `build.py` | Valida a skill e gera os arquivos distribuíveis |
| `estudo-concursos.skill`, `estudo-concursos-prompt-*.md` | **GERADOS.** Nunca edite à mão |
| `tests/` | `test_ranking.py` (inclui teste golden) e `test_build.py` |
| `examples/` | Dados **fictícios** + relatório de referência |

**Fonte da verdade = pasta `estudo-concursos/`.** Depois de editar nela, rode `python build.py` e faça commit dos gerados junto.

## Comandos

```bash
python build.py                       # valida e regenera .skill e prompts
python build.py --check               # falha se os gerados estiverem desatualizados (CI)
python build.py --validate            # só valida a skill
python -m unittest discover -s tests -v
UPDATE_GOLDEN=1 python -m unittest tests.test_ranking   # só se a mudança no relatório for intencional
```

## Regras inegociáveis (vêm dos Princípios da skill)

1. **Nunca invente dados.** Nem em exemplos, nem em testes que pareçam reais. Dados de demonstração têm nome `*_FICTICIA`/`*_FICTICIO` e banca/órgão obviamente falsos.
2. **Todo número e toda afirmação factual precisa de origem.** Afirmação sobre banca, professor, curso ou método atribuído a uma pessoa precisa de **link e data de verificação**; sem fonte, escreva como "regra de bolso" ou remova. Nunca atribua número a pessoa sem link.
3. **Direitos autorais:** não copie provas, questões inteiras nem material pago. Cite fonte, ano, banca e tópico; resuma.
4. **Honestidade sobre acesso:** a skill nunca finge que pesquisou ou que abriu um site. Não adicione raspagem de sites com login/pagamento nem forma de burlar bloqueios.
5. **Sem dados pessoais** do usuário em nenhum arquivo do repositório.
6. **Não prometa compatibilidade que não foi verificada** (ex.: dizer que um assistente específico lê `SKILL.md`). Escreva o que foi testado e como.

## Padrões de qualidade

- **Código:** só biblioteca padrão; nomes em português como já está; funções pequenas e puras (`analisar`, `cruzar_edital`); erros de entrada viram mensagem clara em português (nunca traceback para o usuário final).
- **Todo comportamento novo do `ranking.py` tem teste.** Todo bug corrigido ganha teste de regressão com um comentário dizendo o que quebrava.
- **Mudou o relatório?** Revise o diff do `examples/relatorio_exemplo.md` linha a linha antes de atualizar o golden.
- **Textos da skill:** português claro, instruções no imperativo, uma ideia por item. Detalhe novo vai para `references/`, não para o `SKILL.md`.
- **Toda mudança visível ao usuário:** atualize `CHANGELOG.md` e `metadata.version` no frontmatter do `SKILL.md` (versão semântica simples: 1.3 → 1.4).
- **`description` do `SKILL.md`** decide quando a skill é acionada: deve dizer o que faz **e** quando usar, com as palavras que o usuário usa ("o que mais cai", "edital", "banca"...). Se mudar, atualize `docs/EVALS.md`.

## Definição de pronto

- [ ] `python build.py` rodou e os gerados foram commitados
- [ ] `python build.py --check` e `python -m unittest discover -s tests` passam
- [ ] Teste novo para o comportamento novo (ou justificativa escrita de por que não cabe)
- [ ] `CHANGELOG.md` e versão atualizados
- [ ] Nenhuma afirmação factual nova sem fonte e data
- [ ] README ainda descreve a realidade (tamanhos, comandos, compatibilidade)

## O que perguntar ao Gabriel antes de decidir

- Se a licença **MIT** (já em `LICENSE`) deve mudar (ex.: MIT no código + CC BY 4.0 nos textos).
- Quais assistentes ele quer suportar **oficialmente** e quem vai testar em cada um.
- Se ele tem uma base **real** de provas (com fontes) para substituir os exemplos fictícios.
- Se a lista de professores deve continuar nominal ou virar critérios de escolha.

## Como trabalhar neste repositório com IA

Mudanças pequenas e verificáveis, uma por vez. Para cada tarefa do `docs/BACKLOG.md`: leia os critérios de aceite, implemente, rode os comandos acima e mostre a saída. Se uma tarefa exigir pesquisa na web, cite as URLs consultadas e a data. Se não conseguir verificar algo, diga que não verificou, em vez de afirmar.
