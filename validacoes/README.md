# Validações

Uma pasta por card e funcionalidade; dentro dela, uma pasta por rodada de teste:

```
validacoes/
  3101-aprovacao-de-pedido/
    r1-2026-12-10-fulano/      # rodada 1
      triagem.md               # correlação com a legado: PARIDADE, MISTA ou NOVA
      relatorio.md             # cenários, falhas, pendências e resultado (sem comparação com a legado)
      responsividade.md        # janela menor, tablet e celular, só na homolog
      relatorio-dev.md         # o retorno ao dev (comentário do Azure)
      checklist-dev.json       # o checklist dos ajustes, para a página de correções
      prints/                  # P01-homolog-....png, P02-padrao-....png, T01-legado-... (triagem), R01-homolog-...-390.png
      comparacoes/             # as imagens dos achados, em painéis
      anexos-dev/              # os prints do relatorio-dev.md, na ordem do texto
    r2-2026-12-17-ciclana/     # rodada 2 (reteste depois da correção)
```

As pastas são criadas pelas skills (`qa-triagem-legado`, `qa-funcionalidade-nova`, `qa-responsividade`). Card
triado como PARIDADE fica só com a `triagem.md` (Status `ENCAMINHADA`): a validação dele é no qa-gcpro. Não edite a
pasta de outra pessoa.
