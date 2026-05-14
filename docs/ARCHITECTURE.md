# Arquitetura

## Camadas

```text
Entrada de dados
  - dados simulados
  - CSV do usuário

Processamento
  - validação de schema
  - conversão numérica
  - injeção opcional de anomalia
  - cálculo de score de risco

Aplicação
  - Streamlit
  - métricas
  - matriz de risco
  - RCA local demonstrativo
  - registro HITL

Exportação
  - CSV
  - PDF com ReportLab
```

## Premissas

- O sistema usa dados simulados.
- A IA é representada por motor local demonstrativo.
- A decisão final deve permanecer humana.
- Não há conexão com ambiente industrial real nesta versão pública.
