# Modelo de teste — relatório e impressão

PDF, impressão de documento, exportação para planilha. Junte com `consulta-e-grid.md` (os filtros) e
`transversal-telas-novas.md`.

## Cenários

| # | Cenário | Esperado típico | Fonte |
|---|---|---|---|
| R01 | Gerar com os filtros padrão | abre o PDF sem erro | Modelo |
| R02 | Cabeçalho e rodapé | "Impressão: <data e hora>" e "Página" no topo; rodapé com "Unidade de Negócio: <unidade>" e "GCPro - Gestão Corporativa de Processos" | Padrão ("Impressões seguem o modelo das telas novas") |
| R03 | Linha de filtros no documento | os filtros usados, como escolhidos | Card / Padrão |
| R04 | Filtros que não trazem nada | PDF com o cabeçalho, os filtros e um aviso ("Nenhum … encontrado…") | Padrão ("Relatório sem resultado com cabeçalho e aviso") |
| R05 | Colunas e formatos (data, moeda, quantidade, casas decimais) | os do card; moeda numa linha | Card / Padrão |
| R06 | Totais do documento | batem com a tela (e com a legado, na parte PARECIDA, para o mesmo período) | Card / Legado |
| R07 | Volume que passe de duas páginas | nenhuma linha partida entre páginas; total só no fim; cabeçalho em cada página | Modelo |
| R08 | Texto mais longo que o campo aceita, perto do fim da página | não corta nem sobrepõe | Modelo |
| R09 | Cada agrupamento ou quebra que o card pede (por vendedor, por data) | subtotal por grupo, soma dos grupos = total | Card |
| R10 | Período sem preencher, data impossível | barra com aviso, sem gerar | Padrão |
| R11 | Exportação para planilha, se houver | abre no Excel/LibreOffice com acentos certos, números como número | Modelo |
| R12 | Campo novo da funcionalidade no documento que já existia | aparece onde o card diz | Card |

## Armadilhas do GCPro

- **PDF no Playwright:** o visualizador do Chrome esconde o arquivo; capture desde o primeiro pedido (receita em
  `qa-funcionalidade-nova/references/navegador.md`, "PDF, nas duas telas"). Converta a página para PNG em `prints/`.
- **Relatório pesado:** uma vez, medindo o tempo; na segunda lentidão, pare e diga ao testador.
- **Compare com a legado só na parte PARECIDA**, com os mesmos filtros e o mesmo período; o modelo do documento é o
  das telas novas, mesmo onde a legado é diferente.
- **Leia todas as páginas** do PDF, não só a primeira: linha partida e total na página errada só aparecem no fim.
