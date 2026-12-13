# Estudo para Concursos — by Gabriel Henriques Sales

A skill segue o formato aberto **Agent Skills** (uma pasta com `SKILL.md`), então o mesmo conteúdo funciona em vários assistentes. Conteúdo do pacote:

- `estudo-concursos.skill` — pasta completa (SKILL.md + sites + modelo de relatório + script de ranking).
- `estudo-concursos-prompt-unico.md` — tudo em um único texto para colar em chats sem suporte a skills.

## Como usar em cada lugar

| Onde | Como |
|---|---|
| **Claude (claude.ai / app)** | Baixe `estudo-concursos.skill` e carregue em Configurações → Skills (ou salve pelo card do arquivo, se a sua conta permitir). |
| **Claude Code, Cursor, Codex CLI, Gemini CLI e outros agentes que leem SKILL.md** | Descompacte o `.skill` (é um .zip) e copie a pasta `estudo-concursos/` para o diretório de skills da ferramenta (por exemplo `.claude/skills/` ou o indicado na documentação dela). |
| **Muse (Meta)** | Não há instalação oficial de skills até onde pude confirmar. Abra `estudo-concursos-prompt-unico.md`, cole no início do chat e peça: "Use as instruções acima. Quero estudar para <concurso>". |
| **ChatGPT, Gemini, outros chats** | Mesmo método do Muse: cole o texto único no início da conversa (ou nas instruções de um projeto/GPT/Gem personalizado). |

## O que muda conforme o assistente

- **Com busca na web + Python**: fluxo completo e ranking calculado pelo script.
- **Com busca, sem Python**: o ranking é feito à mão (método descrito na skill).
- **Sem busca**: o assistente entrega a lista de sites e pede que você cole provas, tabela de incidência (TEC Concursos, Estratégia) e edital. Ele não deve fingir que pesquisou.

Dica: em qualquer assistente, a qualidade do resultado depende de você enviar o **edital** (PDF ou texto) e dizer a **banca** e o **cargo**.
