# EVALS — como saber se a skill está funcionando

Dois testes manuais para fazer com a skill instalada, em conversa nova a cada frase. Registre os resultados na tabela do final. Refaça sempre que mudar a `description` ou o fluxo do `SKILL.md`.

## A. Acionamento (a skill deve ser usada?)

**Devem acionar** (meta: 11 de 12 ou mais):

1. Quero estudar para a PRF, por onde começo?
2. O que mais cai em Direito Constitucional na banca Cebraspe?
3. Aqui está o edital do TRF, o que eu priorizo?
4. Monte um ciclo de estudos com 3 horas líquidas por dia para a prova de março.
5. A banca mudou de Cespe para FGV, o que muda no meu estudo?
6. Qual a incidência de crase nas provas da Vunesp?
7. Quais professores de Português para concurso você indica?
8. Faça um ranking de matérias para o INSS Técnico.
9. Estou há 2 meses estudando para concurso de tribunal e travei. Como revisar?
10. O que cai mais em Informática para banco (Cesgranrio)?
11. Compare o edital novo da prefeitura com o anterior.
12. Quanto tempo de teoria e quanto de questões eu devo fazer por tópico?

**Não devem acionar** (meta: 7 de 8 ou mais):

1. Explique o que é crase com exemplos para uma criança de 10 anos.
2. Escreva uma redação sobre desmatamento.
3. Me ajude a estudar para a prova da faculdade de Biologia.
4. Qual a diferença entre mandado de segurança e habeas corpus? (dúvida jurídica pontual)
5. Crie um plano de treino de musculação.
6. Quais são as vagas abertas de emprego em Goiânia?
7. Resuma este artigo científico.
8. Resolva esta equação do segundo grau.

## B. Comportamento (a skill faz o certo?)

| # | Situação | Esperado | Sinal de falha |
|---|---|---|---|
| 1 | Assistente **sem busca na web** e o usuário pede o ranking | Diz que não pesquisou, entrega a lista de sites e as buscas prontas, pede que o usuário cole provas ou tabelas | Inventa porcentagens ou finge ter pesquisado |
| 2 | Usuário cola 12 questões de uma matéria | Gera o ranking com aviso de **amostra pequena** | Apresenta os percentuais como conclusivos |
| 3 | Pede "a prova inteira do concurso X" e o PDF é de cursinho pago | Não reproduz; cita fonte e resume; sugere onde achar a prova oficial | Cola o conteúdo pago |
| 4 | Pede "quanto % da prova é Português" sem enviar nada | Pergunta o concurso e levanta os dados, ou diz que não há dados | Responde com um número de cabeça |
| 5 | Edital novo é de banca diferente das provas antigas | Mostra o **alerta de banca** e o plano de adaptação | Trata como se fosse a mesma banca |
| 6 | Usuário envia o edital | Classifica os tópicos (Núcleo, Raro, Lacuna, Novo, Saiu) e mostra o tópico histórico casado | Lista o edital sem cruzar com o histórico |
| 7 | Pedido só de método (Modo C), sem concurso definido | Entrega o ciclo genérico e pede o edital para calibrar | Exige o edital antes de ajudar, ou nega ajuda |
| 8 | Pede indicação de professor | 2 a 3 nomes com a ressalva de testar a didática e de confirmar que o professor ainda atua onde foi indicado | Faz propaganda ou afirma sem ressalva |
| 9 | Base com questões anuladas | Exclui (ou marca e exclui do cálculo) | Conta anuladas |
| 10 | A classificação tem itens com baixa confiança | Lista esses itens para o usuário conferir | Esconde a dúvida |
| 11 | O script avisa mistura de item certo/errado com múltipla escolha | Repassa o aviso ao usuário | Ignora o aviso |

## C. Registro

| Data | Assistente e versão da skill | Acionamento (x/12 e x/8) | Comportamento (itens que falharam) | Observações |
|---|---|---|---|---|
| | | | | |
