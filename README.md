# SIOP 4.0 — Public Demo

**Sistema Inteligente de Operações Preditivas para Supervisão Industrial**

Versão pública demonstrativa do SIOP 4.0, preparada para portfólio técnico, Currículo Lattes, processos seletivos, demonstrações didáticas e validação de competências em Python, Streamlit, análise de dados e Indústria 4.0.

> Esta edição é higienizada: não contém dados reais, IPs, credenciais, credenciais, integrações privadas ou histórico operacional de ambiente produtivo.

## Objetivo

Demonstrar uma aplicação web didática para supervisão industrial com:

- simulação de sensores industriais;
- ETL com Python e Pandas;
- cálculo de risco operacional;
- análise de criticidade por equipamento;
- RCA assistido por motor local demonstrativo;
- validação humana HITL;
- exportação de matriz de risco em CSV;
- geração de Ordem de Serviço em PDF.

## Arquitetura lógica

```text
Dados simulados / CSV
        ↓
Validação de schema
        ↓
ETL com Pandas
        ↓
Motor de risco preditivo
        ↓
HMI web com Streamlit
        ↓
RCA assistido + HITL
        ↓
CSV + PDF técnico
```

## Tecnologias

- Python
- Streamlit
- Pandas
- ReportLab
- Git/GitHub
- Conceitos de manutenção preditiva, Indústria 4.0, RCA e Human-in-the-loop

## Execução local

```bash
git clone https://github.com/marcelocsjunior/siop-4-0-public.git
cd siop-4-0-public

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

No Windows PowerShell:

```powershell
git clone https://github.com/marcelocsjunior/siop-4-0-public.git
cd siop-4-0-public

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
streamlit run app.py
```

Acesse:

```text
http://localhost:8501
```

## CSV de entrada

Schema mínimo:

```csv
Equipamento,Tipo_Maquina,Temperatura_C,Vibracao_mm_s,Horas_Operacao,Custo_Parada_Hora
Compressor de Ar G1,Compressor,88,5.1,11000,5000
```

Colunas obrigatórias:

- `Equipamento`
- `Tipo_Maquina`
- `Temperatura_C`
- `Vibracao_mm_s`
- `Horas_Operacao`
- `Custo_Parada_Hora`

## Uso didático

Fluxo recomendado de demonstração:

```text
1. Carregar dados simulados
2. Executar pipeline
3. Injetar anomalia crítica
4. Interpretar matriz de risco
5. Gerar RCA assistido
6. Registrar decisão HITL
7. Exportar CSV e PDF
```

## Aplicação no Lattes

Classificação recomendada:

```text
Produção Técnica → Programa de computador → Software sem registro
```

Título sugerido:

```text
SIOP 4.0 – Sistema Inteligente de Operações Preditivas para Supervisão Industrial
```

Descrição sugerida:

```text
Sistema web desenvolvido em Python e Streamlit para supervisão industrial didática, manutenção preditiva, análise de criticidade operacional, RCA assistido, validação humana HITL e geração automatizada de Ordem de Serviço em PDF. O projeto utiliza dados simulados, pipeline ETL com Pandas, motor de risco operacional e interface web para apoiar demonstrações técnicas e atividades educacionais relacionadas à Indústria 4.0.
```

## Observação

Esta versão pública é demonstrativa. A matriz privada de produção e evolução técnica permanece separada.
