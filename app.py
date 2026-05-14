"""
SIOP 4.0 Public Demo
Sistema Inteligente de Operações Preditivas — versão pública demonstrativa.

Esta versão foi higienizada para uso em currículo, Lattes, portfólio e demonstrações.
Não contém dados reais, IPs, credenciais, credenciais, integrações privadas ou histórico operacional.
"""

from __future__ import annotations

import json
import random
from datetime import datetime
from io import BytesIO
from pathlib import Path

import pandas as pd
import streamlit as st
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


APP_VERSION = "SIOP 4.0 Public Demo v1.0.0"

COLUNAS_OBRIGATORIAS = [
    "Equipamento",
    "Tipo_Maquina",
    "Temperatura_C",
    "Vibracao_mm_s",
    "Horas_Operacao",
    "Custo_Parada_Hora",
]

st.set_page_config(
    page_title="SIOP 4.0 Public Demo",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)


def moeda_br(valor: float) -> str:
    """Formata valores monetários no padrão brasileiro."""
    txt = f"R$ {float(valor):,.2f}"
    return txt.replace(",", "X").replace(".", ",").replace("X", ".")


def gerar_demo_data() -> pd.DataFrame:
    """Gera dados simulados para demonstração didática."""
    return pd.DataFrame(
        {
            "Equipamento": [
                "Torno CNC Alpha",
                "Compressor de Ar G1",
                "Esteira Transportadora B",
                "Motor de Inducao M4",
                "Bomba Centrifuga P2",
            ],
            "Tipo_Maquina": ["Torno", "Compressor", "Esteira", "Motor", "Bomba"],
            "Temperatura_C": [65, 88, 45, 92, 78],
            "Vibracao_mm_s": [1.2, 5.1, 0.8, 6.1, 3.4],
            "Horas_Operacao": [4500, 11000, 2000, 15000, 8200],
            "Custo_Parada_Hora": [15000, 5000, 20000, 8000, 6500],
        }
    )


def validar_schema(df_raw: pd.DataFrame) -> pd.DataFrame:
    """Valida o schema mínimo de entrada."""
    faltantes = [col for col in COLUNAS_OBRIGATORIAS if col not in df_raw.columns]
    if faltantes:
        raise ValueError(f"CSV inválido. Colunas ausentes: {', '.join(faltantes)}")

    df = df_raw.copy()
    for col in ["Temperatura_C", "Vibracao_mm_s", "Horas_Operacao", "Custo_Parada_Hora"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if df[COLUNAS_OBRIGATORIAS].isnull().any().any():
        raise ValueError("CSV contém valores vazios ou não numéricos em colunas críticas.")

    return df


def processar_pipeline(df_raw: pd.DataFrame, peso_temp: int, peso_vib: int, injetar_anomalia: bool) -> pd.DataFrame:
    """Executa ETL, simulação de anomalia e cálculo de risco operacional."""
    df = validar_schema(df_raw)

    if injetar_anomalia:
        idx = df[df["Tipo_Maquina"].str.lower() == "compressor"].index
        target_idx = idx[0] if len(idx) else df.index[0]
        df.loc[target_idx, "Vibracao_mm_s"] = 18.5
        df.loc[target_idx, "Temperatura_C"] = 112.0

    def calcular(row: pd.Series) -> pd.Series:
        score = 0
        motivos = []

        if row["Temperatura_C"] > 85:
            score += 4 * peso_temp
            motivos.append("Sobreaquecimento")
        elif row["Temperatura_C"] > 70:
            score += 2 * peso_temp
            motivos.append("Temperatura elevada")

        if row["Vibracao_mm_s"] > 5.0:
            score += 4 * peso_vib
            motivos.append("Vibração anômala")
        elif row["Vibracao_mm_s"] > 3.0:
            score += 2 * peso_vib
            motivos.append("Vibração elevada")

        if row["Horas_Operacao"] > 10000:
            score += 20
            motivos.append("Alerta TBF/vida útil")

        score += random.randint(0, 5)

        if injetar_anomalia and row["Temperatura_C"] >= 110 and row["Vibracao_mm_s"] >= 18:
            score = 99
            motivos = ["COLAPSO EMINENTE: vibração extrema + temperatura crítica"]

        return pd.Series([min(int(score), 100), " | ".join(motivos) or "Sem desvio relevante"])

    df[["Score_Risco", "Motivos_Detectados"]] = df.apply(calcular, axis=1)
    df["Status"] = df["Score_Risco"].apply(lambda x: "CRÍTICO" if x >= 75 else "ALERTA" if x >= 50 else "NORMAL")
    df["Downtime_Evitado_RS"] = (df["Custo_Parada_Hora"] * 8) * (df["Score_Risco"] / 100)
    df["MTBF_Preditivo_h"] = df["Score_Risco"].apply(lambda score: max(2, int(50000 / (score + 1))))
    return df.sort_values(by="Score_Risco", ascending=False)


def gerar_rca_local(df: pd.DataFrame, pergunta: str) -> dict:
    """Gera RCA assistido localmente, sem chamadas externas."""
    ativo = df.iloc[0].to_dict()
    score = int(ativo["Score_Risco"])
    parada = score >= 75

    diagnostico = (
        f"O ativo {ativo['Equipamento']} lidera a criticidade com score {score}/100. "
        f"Motivos detectados: {ativo['Motivos_Detectados']}. "
        "A leitura indica risco operacional que exige validação humana em campo."
    )

    acao = (
        "Executar inspeção imediata, verificar rolamentos, alinhamento, lubrificação, sensores e avaliar parada controlada."
        if parada
        else "Programar inspeção preventiva, acompanhar tendência dos sensores e manter monitoramento reforçado."
    )

    return {
        "modo_ia": "Assistente local demonstrativo",
        "equipamento_prioritario": ativo["Equipamento"],
        "score_risco": score,
        "parada_controlada_recomendada": parada,
        "diagnostico_rca": diagnostico,
        "acao_recomendada": acao,
        "pergunta_operador": pergunta,
        "observacao": "RCA demonstrativo. A decisão final deve permanecer com o humano responsável.",
    }


def _p(texto: str, estilo: ParagraphStyle) -> Paragraph:
    return Paragraph(str(texto).replace("\n", "<br/>"), estilo)


def gerar_pdf_os(df: pd.DataFrame, rca: dict | None) -> bytes:
    """Gera PDF da ordem de serviço em memória."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=1.4 * cm,
        leftMargin=1.4 * cm,
        topMargin=1.4 * cm,
        bottomMargin=1.2 * cm,
    )

    styles = getSampleStyleSheet()
    title = ParagraphStyle(
        "SIOPTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=17,
        leading=21,
        textColor=colors.HexColor("#0F172A"),
        alignment=TA_LEFT,
        spaceAfter=12,
    )
    section = ParagraphStyle(
        "SIOPSection",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#1E293B"),
        spaceBefore=10,
        spaceAfter=8,
    )
    normal = ParagraphStyle(
        "SIOPNormal",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.7,
        leading=12,
        textColor=colors.HexColor("#1F2937"),
    )

    top = df.iloc[0]
    total_opex = float(df["Downtime_Evitado_RS"].sum())

    elements = [
        _p("SIOP 4.0 — Ordem de Serviço Preditiva", title),
        _p("Documento demonstrativo gerado com dados simulados, motor de risco e validação HITL.", normal),
        Spacer(1, 8),
    ]

    resumo = [
        ["Campo", "Valor"],
        ["Ativo prioritário", str(top["Equipamento"])],
        ["Status", str(top["Status"])],
        ["Score de risco", f"{int(top['Score_Risco'])}/100"],
        ["Temperatura", f"{float(top['Temperatura_C']):.1f} °C"],
        ["Vibração", f"{float(top['Vibracao_mm_s']):.2f} mm/s"],
        ["MTBF preditivo", f"{int(top['MTBF_Preditivo_h'])} h"],
        ["Downtime evitado estimado", moeda_br(total_opex)],
    ]

    table = Table(resumo, colWidths=[5.2 * cm, 10.2 * cm])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0F172A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F8FAFC")),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CBD5E1")),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    elements.append(table)

    elements.append(_p("RCA assistido", section))
    if rca:
        elements.append(_p(json.dumps(rca, ensure_ascii=False, indent=2), normal))
    else:
        elements.append(_p("RCA ainda não gerado nesta sessão.", normal))

    elements.append(_p("Validação humana", section))
    elements.append(
        _p(
            "A recomendação é assistiva. A decisão final deve ser validada por responsável técnico antes de qualquer intervenção.",
            normal,
        )
    )

    doc.build(elements)
    buffer.seek(0)
    return buffer.read()


def init_state() -> None:
    if "df_raw" not in st.session_state:
        st.session_state.df_raw = gerar_demo_data()
    if "df_proc" not in st.session_state:
        st.session_state.df_proc = pd.DataFrame()
    if "rca" not in st.session_state:
        st.session_state.rca = None
    if "decisoes" not in st.session_state:
        st.session_state.decisoes = []


def main() -> None:
    init_state()

    st.title("SIOP 4.0 — Public Demo")
    st.caption("Sistema Inteligente de Operações Preditivas para supervisão industrial didática.")

    with st.sidebar:
        st.header("Controles")
        st.caption(APP_VERSION)

        uploaded = st.file_uploader("Carregar CSV operacional", type=["csv"])
        if uploaded is not None:
            st.session_state.df_raw = pd.read_csv(uploaded)

        if st.button("Usar dados de demonstração", width="stretch"):
            st.session_state.df_raw = gerar_demo_data()
            st.session_state.rca = None

        st.divider()
        peso_temp = st.slider("Peso da temperatura", 1, 10, 6)
        peso_vib = st.slider("Peso da vibração", 1, 10, 8)
        injetar = st.toggle("Injetar anomalia crítica", value=False)

        if st.button("Executar pipeline", type="primary", width="stretch"):
            try:
                st.session_state.df_proc = processar_pipeline(st.session_state.df_raw, peso_temp, peso_vib, injetar)
                st.success("Pipeline executado.")
            except Exception as exc:
                st.error(str(exc))

    df = st.session_state.df_proc
    if df.empty:
        st.info("Execute o pipeline no menu lateral para iniciar a análise.")
        st.dataframe(st.session_state.df_raw, width="stretch", hide_index=True)
        return

    k1, k2, k3, k4 = st.columns(4)
    top = df.iloc[0]
    k1.metric("Ativo prioritário", top["Equipamento"])
    k2.metric("Score de risco", int(top["Score_Risco"]))
    k3.metric("Status", top["Status"])
    k4.metric("Downtime evitado", moeda_br(df["Downtime_Evitado_RS"].sum()))

    st.subheader("Matriz de risco")
    st.dataframe(
        df[
            [
                "Equipamento",
                "Tipo_Maquina",
                "Temperatura_C",
                "Vibracao_mm_s",
                "Horas_Operacao",
                "Score_Risco",
                "Status",
                "Motivos_Detectados",
                "Downtime_Evitado_RS",
                "MTBF_Preditivo_h",
            ]
        ],
        width="stretch",
        hide_index=True,
    )

    tab1, tab2, tab3 = st.tabs(["RCA assistido", "Validação HITL", "Exportações"])

    with tab1:
        pergunta = st.text_area("Pergunta do operador", value="Validar anomalia e sugerir RCA.")
        if st.button("Gerar RCA local", width="stretch"):
            st.session_state.rca = gerar_rca_local(df, pergunta)
        if st.session_state.rca:
            st.json(st.session_state.rca)

    with tab2:
        st.markdown("### Registro de decisão humana")
        with st.form("hitl"):
            hipotese = st.text_area("Hipótese técnica")
            decisao = st.selectbox(
                "Decisão",
                ["Inspecionar", "Planejar manutenção", "Parar equipamento", "Monitorar", "Escalar para engenharia"],
            )
            justificativa = st.text_area("Justificativa técnica/econômica")
            submitted = st.form_submit_button("Registrar decisão")
        if submitted:
            if len(hipotese.strip()) < 20 or len(justificativa.strip()) < 20:
                st.error("Preencha hipótese e justificativa com pelo menos 20 caracteres.")
            else:
                registro = {
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                    "equipamento": str(top["Equipamento"]),
                    "score_risco": int(top["Score_Risco"]),
                    "decisao": decisao,
                    "hipotese": hipotese.strip(),
                    "justificativa": justificativa.strip(),
                }
                st.session_state.decisoes.append(registro)
                st.success("Decisão HITL registrada nesta sessão.")

        if st.session_state.decisoes:
            st.dataframe(pd.DataFrame(st.session_state.decisoes), width="stretch", hide_index=True)

    with tab3:
        csv_bytes = df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            "Baixar matriz de risco em CSV",
            data=csv_bytes,
            file_name="siop_public_demo_matriz_risco.csv",
            mime="text/csv",
            width="stretch",
        )

        pdf_bytes = gerar_pdf_os(df, st.session_state.rca)
        st.download_button(
            "Baixar Ordem de Serviço em PDF",
            data=pdf_bytes,
            file_name="siop_public_demo_ordem_servico.pdf",
            mime="application/pdf",
            width="stretch",
        )


if __name__ == "__main__":
    main()
