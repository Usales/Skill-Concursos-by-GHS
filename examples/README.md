# Exemplos

**Todos os dados aqui são FICTÍCIOS**, criados só para demonstrar o formato dos arquivos e a saída do script. Banca, órgão e cargo ("BancaExemplo" etc.) não existem, e os números não dizem nada sobre provas reais.

| Arquivo | Para que serve |
|---|---|
| `base_exemplo_FICTICIA.csv` | Base de questões já classificadas (formato do Passo 2 da skill) |
| `edital_exemplo_FICTICIO.csv` | Edital novo, com `peso`, `eliminatoria` e `dominio` |
| `edital_anterior_exemplo_FICTICIO.csv` | Edital anterior, para marcar "Novo no edital" e "Saíram" |
| `relatorio_exemplo.md` | Saída do script com esses três arquivos (teste de regressão) |

Para regenerar o relatório depois de uma mudança **intencional** no script:

```bash
UPDATE_GOLDEN=1 python -m unittest tests.test_ranking
```

Nunca troque estes arquivos por dados reais sem citar a fonte de cada prova.
