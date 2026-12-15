# BACKLOG — o que falta para a skill ficar excelente

Leia antes `AGENTS.md`. Cada tarefa tem **critérios de aceite** verificáveis. Faça uma por vez, mostre a saída dos comandos e atualize `CHANGELOG.md`. Se uma tarefa exigir pesquisa, cite as URLs consultadas e a data. Se não conseguir verificar algo, escreva que não verificou.

Estado na v1.3: script corrigido e com testes, build reproduzível, exemplos fictícios, CI, prompt compacto. O que segue é o que **ainda** pesa na qualidade.

## P0 — Antes de divulgar (dono do projeto)

**P0.1 Escolher a licença.** ~~Pendente~~ → **Feito:** MIT em `LICENSE` (Gabriel pode trocar depois se quiser CC BY nos textos).

**P0.2 Testar a instalação de verdade.** Instalar `estudo-concursos.skill` em cada ambiente que o README cita e anotar o resultado em `docs/COMPATIBILIDADE.md` (tabela: ambiente | como instalou | data do teste | resultado | observações). Aceite: nenhuma linha do README sobre compatibilidade sem uma linha correspondente testada; o que não foi testado fica escrito como "não testado".

**P0.3 Criar a Release v1.3** no GitHub com os três arquivos gerados anexados.

## P1 — Qualidade do conteúdo (precisa de pesquisa na web)

**P1.1 Fonte para cada atribuição em `references/metodo-estudo.md`.** Hoje há métodos e números ligados a nomes (ex.: ciclo "Meirelles", revisão via questões "Diogo Moreira", proporção de horas líquidas) sem link. Para cada um: achar a fonte pública e colocar link e data, ou reescrever como "regra de bolso comum" sem nome. Aceite: (a) nenhuma linha com nome de pessoa e número sem URL ou sem a marca `[sem fonte]`; (b) um teste em `tests/` que falha se aparecer um nome da lista de atribuições sem URL na mesma linha.

**P1.2 Revisar `references/professores-e-fontes.md`.** A lista nominal envelhece rápido e não foi verificada nome a nome. Para cada nome: plataforma atual, link da fonte e `verificado em AAAA-MM-DD`. Remover quem não puder ser verificado. Colocar no topo a data da revisão e um aviso de validade de 6 meses. Considerar trocar parte da lista por **critérios para escolher professor** (didática, atualização, questões comentadas). Aceite: zero nomes sem fonte e data.

**P1.3 Criar `references/taxonomia-topicos.md`.** Vocabulário padronizado de tópicos, com sinônimos, para ao menos 8 matérias (Português, Raciocínio Lógico, Matemática, Informática, Direito Constitucional, Administrativo, Penal, Processo Penal), derivado da estrutura de editais públicos (citar 3 ou mais editais por matéria). O Passo 2 da skill passa a mandar **escolher o tópico dessa lista**. Aceite: arquivo criado e citado no `SKILL.md` (o `build.py --validate` já confere que o arquivo citado existe); acrescentar a `build.py` o anexo correspondente nos prompts; testes passando.

**P1.4 Verificar as generalizações de `references/estilos-bancas.md`.** Cada afirmação sobre uma banca (penalização de erro, tipo de questão, estilo) precisa de fonte e data, ou de marca "confirmar no edital". Aceite: nenhuma afirmação sem uma das duas coisas.

**P1.5 Auditoria por amostragem no Passo 2.** A classificação de cada questão em matéria e tópico é feita pela IA e erra. Acrescentar ao `SKILL.md`: depois de classificar, mostrar ao usuário até 10 questões sorteadas para conferência e listar todas com `confianca` menor que 0,7. Aceite: texto no `SKILL.md` (sem passar de 500 linhas) e cenário correspondente em `docs/EVALS.md`.

## P2 — Script

**P2.1 Medir e melhorar o casamento de tópicos.** Criar `tests/casamentos.csv` com 40 ou mais pares (tópico de edital público ↔ tópico do histórico esperado, ou "nenhum"), em várias matérias. Medir acerto. Meta: 90% ou mais corretos e zero falsos positivos entre matérias diferentes. Ajustar limiar e estratégia (sinônimos opcionais via `--sinonimos arquivo.csv`). Mostrar no relatório os casamentos com similaridade entre 0,78 e 0,88 como "conferir". Aceite: teste que calcula o acerto e falha abaixo da meta.

**P2.2 `--xlsx-out` opcional (openpyxl).** O Passo 7 oferece planilha. Gerar abas Ranking e Edital. Sem openpyxl, mensagem clara e o resto continua funcionando. Aceite: teste que pula se a biblioteca não estiver instalada.

**P2.3 Separar `item` e `questao`.** Quando a base mistura os dois tipos, oferecer `--so-tipo item|questao` e avisar qual foi usado. Aceite: teste com base mista.

**P2.4 `--sensibilidade`.** Rodar com meia-vida 2, 4 e 8 e informar se o top 10 muda. Aceite: teste; mencionar no Passo 3.

**P2.5 Domínio por matéria.** Aceitar `--dominio-materia "Português=0.6;Informática=0.2"` quando o usuário só sabe o nível por matéria. Aceite: teste e menção no Passo 7.

## P3 — Manutenção

- **P3.1** Configurar `ruff` (ou `flake8`) e `black` e rodar no CI.
- **P3.2** README curto em inglês.
- **P3.3** Decidir (Gabriel) se o `.skill` continua versionado ou passa a ser só anexo de release. Se sair do repositório, ajustar `build.py --check` e o CI.
- **P3.4** Hook de pre-commit que roda `python build.py --check`.

## Regras para o exemplo real

Os exemplos de `examples/` continuam fictícios. Só crie um exemplo com provas reais se o Gabriel fornecer a base **com a fonte de cada prova** (banca, ano, link). Nunca complete dados "de cabeça".
