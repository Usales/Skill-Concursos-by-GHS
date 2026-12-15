# Estudo para Concursos — by Gabriel Henriques Sales

Skill de estudo para concursos públicos brasileiros: busca provas anteriores, monta o ranking de incidência (matéria e tópico), cruza com o edital, alerta mudança de banca e monta o plano (ciclo de estudos e revisão via questões).

Segue o formato aberto **Agent Skills** (uma pasta com `SKILL.md`). Versão atual: **1.3** (veja o [CHANGELOG](CHANGELOG.md)). Licença: [MIT](LICENSE).

## O que tem aqui

| Arquivo | O que é | Editar à mão? |
|---|---|---|
| `estudo-concursos/` | **Fonte da verdade**: `SKILL.md`, `references/` e `scripts/ranking.py` | **Sim** |
| `estudo-concursos.skill` | A pasta acima empacotada (zip) para instalar | Não, é gerado |
| `estudo-concursos-prompt-unico.md` | Tudo em um texto (~55 KB), para chats sem suporte a skills | Não, é gerado |
| `estudo-concursos-prompt-nucleo.md` | Versão compacta (~22 KB): método + sites + modelo de relatório | Não, é gerado |
| `build.py` | Valida a skill e gera os três arquivos acima | Sim |
| `tests/` | Testes do script de ranking e do build | Sim |
| `examples/` | Dados **fictícios** e o relatório que o script gera com eles | Sim |
| `AGENTS.md`, `docs/` | Instruções e plano de trabalho para quem for evoluir o projeto (pessoas ou IA) | Sim |

## Como usar em cada lugar

| Onde | Como |
|---|---|
| **Claude (claude.ai / app)** | Baixe `estudo-concursos.skill` e carregue em Configurações → Skills (ou salve pelo card do arquivo, se a sua conta permitir). |
| **Claude Code e outros agentes que leem SKILL.md** | Descompacte o `.skill` (é um .zip) e copie a pasta `estudo-concursos/` para o diretório de skills da ferramenta (por exemplo `.claude/skills/` ou o indicado na documentação dela). Confira na documentação de cada ferramenta se ela lê `SKILL.md`. |
| **Muse, ChatGPT, Gemini e outros chats** | Cole um dos textos no início da conversa (ou nas instruções de um projeto/GPT/Gem) e peça: "Use as instruções acima. Quero estudar para *concurso*". Use o **compacto** na maioria dos casos e o **completo** quando o assistente executa Python ou você quer bancas, método e professores. |

Dica: a qualidade depende de você enviar o **edital** (PDF ou texto) e dizer a **banca**, o **cargo** e suas **horas líquidas** de estudo.

## O que muda conforme o assistente

- **Busca na web + Python**: fluxo completo e ranking calculado pelo script.
- **Busca, sem Python**: o ranking é feito à mão (método descrito na skill).
- **Sem busca**: o assistente entrega a lista de sites e pede que você cole provas, tabela de incidência e edital. Ele não deve fingir que pesquisou.

## O script de ranking

```bash
python estudo-concursos/scripts/ranking.py examples/base_exemplo_FICTICIA.csv \
  --edital examples/edital_exemplo_FICTICIO.csv \
  --edital-anterior examples/edital_anterior_exemplo_FICTICIO.csv
```

Só usa a biblioteca padrão do Python 3.11+ (CI testa 3.11 e 3.12). Ele:

- calcula incidência por matéria e tópico, com peso por recência e relevância;
- marca **Núcleo** (tópicos dentro dos primeiros 80% da incidência), **Cobrado**, **Raro** e **Lacuna**;
- cruza com o edital (`peso`, `eliminatoria` e `dominio` são opcionais) e calcula uma **Prioridade** de 0 a 100;
- com `--edital-anterior`, marca **Novo no edital** e lista o que **saiu**;
- avisa sobre amostra pequena, mistura de item certo/errado com múltipla escolha, classificações de baixa confiança e linhas ignoradas.

Os dados em `examples/` são **inventados só para demonstração**. Não representam provas reais.

## Para quem for editar

```bash
python build.py                       # valida e regenera .skill e prompts
python build.py --check               # confere se os gerados estão em dia (usado no CI)
python -m unittest discover -s tests  # roda os testes
```

Edite só a pasta `estudo-concursos/`. Depois rode `python build.py` e faça commit dos arquivos gerados junto. Mais detalhes em [AGENTS.md](AGENTS.md) e [docs/BACKLOG.md](docs/BACKLOG.md).
