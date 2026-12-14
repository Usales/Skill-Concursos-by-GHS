# Exemplo mínimo

Na raiz do repo (ou com o path do script):

```bash
python estudo-concursos/scripts/ranking.py examples/base-exemplo.csv --ano-ref 2026 --top 10
python estudo-concursos/scripts/ranking.py examples/base-exemplo.csv --edital examples/edital-exemplo.csv --dominio examples/dominio-exemplo.csv --prioridade-out /tmp/prio.csv
python estudo-concursos/scripts/ranking.py --self-check
```

Esperado: ranking com %; no cruzamento com edital, **Núcleo** nos tópicos do Pareto ~80%; **LACUNA** em Pontuação / Licitações / Controle; coluna de prioridade calibrada pelo domínio.
