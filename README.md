# Códigos Fiscais NCM · JBC Micro Sistemas

A ferramenta Códigos Fiscais NCM (IBS/CBS, CST, cClassTrib, IPI de 2027 e Imposto Seletivo) com a identidade da JBC,
para uso interno da equipe.

- **Usar:** abra `index.html` no Chrome ou no Edge. Funciona sem instalar nada (só a fonte Lato vem da internet).
- **De onde vem:** `montar.py` pega a ferramenta da marca já montada
  (`../marca-codigos-ncm/produto/codigos-ncm-ibs-cbs.html`) e troca só o visual: Lato, vinho #990024, logo da JBC,
  sem Personalizar e sem a assinatura da Contabilidade por Isabela. Dados e regras são os mesmos.
- **Atualizar:** atualize e confira a ferramenta da marca (`marca-codigos-ncm`: `scripts/montar.py` e
  `scripts/conferencia/conferir.sh`, que tem que dar 0 divergências) e depois rode `python3 montar.py` aqui.
