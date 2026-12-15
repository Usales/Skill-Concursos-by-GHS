# Changelog

## 1.3.1
- **CI:** matrix passa a usar Python 3.11 e 3.12 (`ubuntu-latest` / Ubuntu 26.04 não oferece mais 3.8 no `setup-python`). `fail-fast: false` para um job não cancelar o outro.

## 1.3
- **Corrigido:** o `.skill` agora é gerado com `/` nos nomes dos arquivos (antes tinha `\`, o que quebrava a instalação fora do Windows).
- **Corrigido:** `ranking.py` não quebra mais com tópico vazio ou só com símbolos (`norm()` devolvia lista).
- **Corrigido:** o rótulo "Núcleo" agora usa a curva dos 80% (antes, em bases pequenas, nenhum tópico chegava a ser Núcleo).
- **Novo no `ranking.py`:** coluna de **Prioridade** (incidência × peso × (1 − domínio) × fator eliminatória), `--edital-anterior` ("Novo no edital" e "Saíram do edital"), avisos de amostra pequena, mistura item/questão e baixa confiança, `--json-out`, agrupamento de nomes com acento/caixa diferentes, casamento de tópicos mais cuidadoso entre matérias.
- **Novo:** `build.py` gera o `.skill` e os prompts a partir da pasta-fonte (builds reproduzíveis; `--check` para CI).
- **Novo:** `estudo-concursos-prompt-nucleo.md` (versão compacta, ~22 KB).
- **Novo:** testes automatizados, exemplos fictícios com relatório de referência, CI, `AGENTS.md` e `docs/` (BACKLOG e EVALS).
- `SKILL.md`: colunas `qtd`, `tipo` e `confianca` na base; colunas `peso`, `eliminatoria` e `dominio` no edital; `compatibility` não promete mais suporte a assistentes não verificados.

## 1.2
- Ciclo de estudos, revisão via questões, perfis de bancas, professores e fontes, Modo C.
