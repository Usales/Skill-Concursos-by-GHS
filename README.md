# Estudo para Concursos — by Gabriel Henriques Sales

Skill no formato aberto **Agent Skills** (`SKILL.md` + referências + script). Licença: [MIT](LICENSE).

## Instalação rápida

| Onde | Como |
|---|---|
| **Claude (claude.ai) com Skills** | Baixe `estudo-concursos.skill` da [última release](https://github.com/Usales/Skill-Concursos-by-GHS/releases) (preferível) ou da raiz do repo e carregue em Configurações → Skills. |
| **Cursor / Claude Code / Codex / Gemini CLI** | Copie a pasta `estudo-concursos/` para o diretório de skills da ferramenta. |
| **Muse, ChatGPT, Gemini (chat web)** | Não há `.skill`. Cole `estudo-concursos-prompt-nucleo.md`. Se precisar de bancas/método/professores/script, cole o anexo do repo ou use `estudo-concursos-prompt-unico.md` (completo, maior). |

## Build (obrigatório após editar a pasta)

```bash
python build.py --check
```

Isso regenera o zip **com barras `/`** (compatível com Linux/macOS/claude.ai), o prompt-núcleo e o prompt completo, e roda o self-check do `ranking.py`.

Não use `Compress-Archive` do PowerShell para o `.skill` — ele grava `\` nos nomes.

## Exemplo

Veja `examples/README.md` (CSV mínimo + comandos).

## O que a skill faz

1. Busca provas / incidência  
2. Ranking ponderado (recência × relevância)  
3. Cruza edital (Núcleo = Pareto ~80%)  
4. Prioridade com `--dominio`  
5. Adapta por banca + ciclo de estudos  

Detalhes: `CHANGELOG.md` e `estudo-concursos/SKILL.md`.
