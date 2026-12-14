# Changelog

## 1.3 — 2026-03-13

- Corrige empacotamento do `.skill`: zip com separador `/` (POSIX), via `build.py` / `zipfile`.
- `ranking.py`: `norm()` não quebra com tópico vazio; linhas sem matéria/tópico são ignoradas.
- `ranking.py`: rótulo **Núcleo** = Pareto ~80% (não mais 1,5× a média).
- `ranking.py`: `--dominio`, `--prioridade-out`, colunas opcionais `peso`/`eliminatoria` no edital; `--self-check`.
- `build.py` gera `.skill`, `prompt-nucleo` e `prompt-unico` (completo).
- Compatibilidade alinhada: skills nativas vs. colar prompt (Muse/ChatGPT/Gemini web).
- Lista de professores enxuta + data de verificação; 75% horas líquidas como regra de bolso.
- Exemplos em `examples/`, `LICENSE` (MIT), este CHANGELOG.

## 1.2 — 2026-03-13

- Referências: método (Meirelles/Diogo Moreira), estilos de bancas, professores.
- Modo C (só método/professor); Passo 7 com ciclo e revisão via questões.
- Prompt único expandido com anexos.

## 1.1 — (publicação inicial no GitHub)

- Fluxo de provas → ranking → edital → plano; `ranking.py` e sites de provas.
