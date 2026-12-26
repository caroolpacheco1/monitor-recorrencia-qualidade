# Monitor de Recorrência e Qualidade

Ferramenta em Python para analisar tickets de suporte técnico (com dados fictícios), calcular recorrência por cliente/categoria, MTTR médio e violações de SLA.

## Contexto
Em operações de suporte N1/N2/N3, falhas repetidas costumam esconder problemas de causa raiz. Este projeto simula uma triagem automatizada de qualidade a partir de um CSV anonimizado.

## Estrutura
- `dados/tickets.csv`: dataset fictício de tickets.
- `src/monitor.py`: cálculo de recorrência, MTTR médio e SLA.

## Como executar
```bash
python src/monitor.py
