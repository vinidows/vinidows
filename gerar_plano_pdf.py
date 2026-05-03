"""
Gerador de PDF — Plano de 12 Semanas para Meia Maratona
Atleta: Engenheiro de Plataforma, 24 anos, praticante de Jiu-Jitsu
Prova alvo: 26 de julho
"""

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, ListFlowable, ListItem, HRFlowable
)
from reportlab.pdfgen import canvas


# ---------- Paleta ----------
COR_PRIMARIA = colors.HexColor("#0B3D2E")      # verde escuro (atleta)
COR_SECUNDARIA = colors.HexColor("#C8A951")    # dourado
COR_FUNDO_HEADER = colors.HexColor("#0B3D2E")
COR_FUNDO_SUB = colors.HexColor("#1F5D44")
COR_LINHA_PAR = colors.HexColor("#F4F1EA")
COR_LINHA_IMPAR = colors.HexColor("#FFFFFF")
COR_TEXTO = colors.HexColor("#1A1A1A")
COR_DESTAQUE = colors.HexColor("#A02828")
COR_CINZA = colors.HexColor("#666666")


# ---------- Estilos ----------
styles = getSampleStyleSheet()

estilo_titulo_capa = ParagraphStyle(
    "TituloCapa", parent=styles["Title"],
    fontName="Helvetica-Bold", fontSize=30, leading=36,
    textColor=COR_PRIMARIA, alignment=TA_CENTER, spaceAfter=10,
)
estilo_subtitulo_capa = ParagraphStyle(
    "SubtituloCapa", parent=styles["Normal"],
    fontName="Helvetica", fontSize=14, leading=20,
    textColor=COR_CINZA, alignment=TA_CENTER, spaceAfter=4,
)
estilo_h1 = ParagraphStyle(
    "H1", parent=styles["Heading1"],
    fontName="Helvetica-Bold", fontSize=18, leading=22,
    textColor=COR_PRIMARIA, spaceBefore=14, spaceAfter=8,
)
estilo_h2 = ParagraphStyle(
    "H2", parent=styles["Heading2"],
    fontName="Helvetica-Bold", fontSize=13, leading=17,
    textColor=COR_FUNDO_SUB, spaceBefore=10, spaceAfter=6,
)
estilo_h3 = ParagraphStyle(
    "H3", parent=styles["Heading3"],
    fontName="Helvetica-Bold", fontSize=11, leading=14,
    textColor=COR_DESTAQUE, spaceBefore=8, spaceAfter=4,
)
estilo_corpo = ParagraphStyle(
    "Corpo", parent=styles["Normal"],
    fontName="Helvetica", fontSize=10, leading=14,
    textColor=COR_TEXTO, alignment=TA_JUSTIFY, spaceAfter=4,
)
estilo_bullet = ParagraphStyle(
    "Bullet", parent=estilo_corpo,
    leftIndent=12, bulletIndent=2, spaceAfter=2,
)
estilo_bullet_sub = ParagraphStyle(
    "BulletSub", parent=estilo_corpo,
    leftIndent=28, bulletIndent=18, spaceAfter=2,
    fontSize=9.5, leading=13,
)
estilo_caixa = ParagraphStyle(
    "Caixa", parent=estilo_corpo,
    fontName="Helvetica-Oblique", fontSize=9.5, leading=13,
    textColor=COR_FUNDO_SUB,
)
estilo_celula = ParagraphStyle(
    "Celula", parent=styles["Normal"],
    fontName="Helvetica", fontSize=8.8, leading=11,
    textColor=COR_TEXTO, alignment=TA_LEFT,
)
estilo_celula_centro = ParagraphStyle(
    "CelulaCentro", parent=estilo_celula, alignment=TA_CENTER,
)
estilo_celula_negrito = ParagraphStyle(
    "CelulaBold", parent=estilo_celula,
    fontName="Helvetica-Bold", alignment=TA_CENTER,
)


# ---------- Helpers ----------
def p(txt, style=estilo_corpo):
    return Paragraph(txt, style)


def bullets(itens, style=estilo_bullet):
    return ListFlowable(
        [ListItem(p(t, style), leftIndent=10, value="•") for t in itens],
        bulletType="bullet", bulletColor=COR_SECUNDARIA, bulletFontSize=10,
        leftIndent=14, spaceBefore=2, spaceAfter=6,
    )


def estilo_tabela(num_linhas, larguras_zebra=True):
    estilo = [
        ("BACKGROUND", (0, 0), (-1, 0), COR_FUNDO_HEADER),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 9.5),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 1), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
        ("LINEBELOW", (0, 0), (-1, 0), 1.2, COR_SECUNDARIA),
    ]
    if larguras_zebra:
        for i in range(1, num_linhas):
            cor = COR_LINHA_PAR if i % 2 == 1 else COR_LINHA_IMPAR
            estilo.append(("BACKGROUND", (0, i), (-1, i), cor))
    return TableStyle(estilo)


def caixa_destaque(texto, cor_fundo=colors.HexColor("#FFF8E1"),
                   cor_borda=COR_SECUNDARIA):
    par = Paragraph(texto, estilo_caixa)
    t = Table([[par]], colWidths=[16.5 * cm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), cor_fundo),
        ("BOX", (0, 0), (-1, -1), 1, cor_borda),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


# ---------- Cabeçalho/Rodapé ----------
def cabecalho_rodape(canv: canvas.Canvas, doc):
    canv.saveState()
    largura, altura = A4

    canv.setFillColor(COR_PRIMARIA)
    canv.rect(0, altura - 1.2 * cm, largura, 1.2 * cm, fill=1, stroke=0)
    canv.setFillColor(COR_SECUNDARIA)
    canv.rect(0, altura - 1.25 * cm, largura, 0.05 * cm, fill=1, stroke=0)

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 10)
    canv.drawString(2 * cm, altura - 0.78 * cm,
                    "PLANO DE TREINO — MEIA MARATONA")
    canv.setFont("Helvetica", 9)
    canv.drawRightString(largura - 2 * cm, altura - 0.78 * cm,
                         "Prova: 26 de julho de 2026")

    canv.setFillColor(COR_CINZA)
    canv.setFont("Helvetica", 8)
    canv.drawString(2 * cm, 1.2 * cm,
                    "Treinador especialista | Atletas de combate e força")
    canv.drawRightString(largura - 2 * cm, 1.2 * cm,
                         f"Página {doc.page}")
    canv.setStrokeColor(COR_SECUNDARIA)
    canv.setLineWidth(0.6)
    canv.line(2 * cm, 1.45 * cm, largura - 2 * cm, 1.45 * cm)

    canv.restoreState()


def capa(canv: canvas.Canvas, doc):
    canv.saveState()
    largura, altura = A4

    canv.setFillColor(COR_PRIMARIA)
    canv.rect(0, 0, largura, altura, fill=1, stroke=0)

    canv.setFillColor(COR_SECUNDARIA)
    canv.rect(0, altura / 2 + 4 * cm, largura, 0.15 * cm, fill=1, stroke=0)
    canv.rect(0, altura / 2 - 5 * cm, largura, 0.15 * cm, fill=1, stroke=0)

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 14)
    canv.drawCentredString(largura / 2, altura / 2 + 5 * cm,
                           "PLANO DE TREINO PERSONALIZADO")

    canv.setFillColor(COR_SECUNDARIA)
    canv.setFont("Helvetica-Bold", 36)
    canv.drawCentredString(largura / 2, altura / 2 + 2 * cm,
                           "MEIA MARATONA")
    canv.setFont("Helvetica-Bold", 36)
    canv.drawCentredString(largura / 2, altura / 2 + 0.7 * cm, "21 KM")

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica", 14)
    canv.drawCentredString(largura / 2, altura / 2 - 1 * cm,
                           "12 Semanas de Preparação Específica")
    canv.setFont("Helvetica-Oblique", 11)
    canv.drawCentredString(largura / 2, altura / 2 - 2 * cm,
                           "Atleta de Jiu-Jitsu  |  Musculação  |  Turnos 12h")

    canv.setFillColor(COR_SECUNDARIA)
    canv.setFont("Helvetica-Bold", 12)
    canv.drawCentredString(largura / 2, altura / 2 - 3.7 * cm,
                           "PROVA: 26 DE JULHO DE 2026")

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica", 9)
    canv.drawCentredString(largura / 2, 2.5 * cm,
                           "Treinador especialista em corrida para atletas "
                           "de esportes de combate e força")
    canv.setFont("Helvetica-Oblique", 8)
    canv.drawCentredString(largura / 2, 2 * cm,
                           "Documento técnico — uso pessoal do atleta")

    canv.restoreState()


# ---------- Conteúdo ----------
def construir_conteudo():
    el = []

    el.append(Spacer(1, 0.2 * cm))
    el.append(p("Perfil do Atleta", estilo_h1))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    perfil = [
        [p("<b>Idade</b>", estilo_celula), p("24 anos", estilo_celula),
         p("<b>Peso</b>", estilo_celula), p("66 kg", estilo_celula)],
        [p("<b>Profissão</b>", estilo_celula),
         p("Engenheiro de Plataforma — turnos 12h (16h e 04h)",
           estilo_celula),
         p("<b>Garmin</b>", estilo_celula),
         p("Forerunner (HR, HRV, Body Battery)", estilo_celula)],
        [p("<b>Modalidades</b>", estilo_celula),
         p("Jiu-Jitsu (experiente), musculação, corrida 5 km regular",
           estilo_celula),
         p("<b>Calçados</b>", estilo_celula),
         p("Olympikus Grafeno 3 (placa) + Nike Pegasus 39",
           estilo_celula)],
        [p("<b>Disponibilidade</b>", estilo_celula),
         p("3 dias de corrida + Musculação/JJ nos demais", estilo_celula),
         p("<b>Objetivo</b>", estilo_celula),
         p("Concluir 1ª Meia (21 km) em 26/07", estilo_celula)],
    ]
    t_perfil = Table(perfil, colWidths=[3 * cm, 6.2 * cm, 2.6 * cm, 5 * cm])
    t_perfil.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), COR_LINHA_PAR),
        ("BACKGROUND", (2, 0), (2, -1), COR_LINHA_PAR),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    el.append(t_perfil)
    el.append(Spacer(1, 0.4 * cm))

    el.append(caixa_destaque(
        "<b>Princípio do plano:</b> abordagem <b>polarizada</b> "
        "(80% fácil / 20% intenso). Protege articulações, "
        "maximiza adaptação cardiovascular e respeita o estresse "
        "sistêmico do BJJ + musculação + turnos noturnos."
    ))

    # ===== 1. ESTRUTURA MACRO =====
    el.append(Spacer(1, 0.5 * cm))
    el.append(p("1. Estrutura Macro — 12 Semanas", estilo_h1))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    macro = [
        [p("<b>Fase</b>", estilo_celula_negrito),
         p("<b>Semanas</b>", estilo_celula_negrito),
         p("<b>Foco</b>", estilo_celula_negrito),
         p("<b>Volume Semanal</b>", estilo_celula_negrito),
         p("<b>Pico do Longo</b>", estilo_celula_negrito)],
        [p("<b>Base Aeróbica</b>", estilo_celula),
         p("1 a 4", estilo_celula_centro),
         p("Adaptação tendínea + economia de corrida", estilo_celula),
         p("18 → 28 km", estilo_celula_centro),
         p("8 → 12 km", estilo_celula_centro)],
        [p("<b>Construção</b>", estilo_celula),
         p("5 a 8", estilo_celula_centro),
         p("Limiar e potência aeróbica", estilo_celula),
         p("30 → 40 km", estilo_celula_centro),
         p("14 → 18 km", estilo_celula_centro)],
        [p("<b>Pico Específico</b>", estilo_celula),
         p("9 e 10", estilo_celula_centro),
         p("Resistência específica de prova", estilo_celula),
         p("42 → 45 km", estilo_celula_centro),
         p("19 → 21 km", estilo_celula_centro)],
        [p("<b>Polimento (Taper)</b>", estilo_celula),
         p("11 e 12", estilo_celula_centro),
         p("Supercompensação e prova", estilo_celula),
         p("32 → 18 km", estilo_celula_centro),
         p("14 km → Prova", estilo_celula_centro)],
    ]
    t_macro = Table(
        macro, colWidths=[3.5 * cm, 1.8 * cm, 6.2 * cm, 2.7 * cm, 2.6 * cm]
    )
    t_macro.setStyle(estilo_tabela(len(macro)))
    el.append(t_macro)

    # ===== 2. CRONOGRAMA DETALHADO =====
    el.append(PageBreak())
    el.append(p("2. Cronograma Detalhado — 3 Treinos/Semana", estilo_h1))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    el.append(caixa_destaque(
        "<b>Zonas de FC (use o Garmin):</b> "
        "Z1 70–76% • Z2 76–82% (base) • Z3 82–87% (limiar leve) • "
        "Z4 87–92% (limiar) • Z5 92%+ (VO2máx). "
        "<b>PMM</b> = Pace estimado de Meia Maratona. "
        "<b>aq</b> = aquecimento • <b>desq</b> = desaquecimento • "
        "<b>rec</b> = recuperação."
    ))
    el.append(Spacer(1, 0.4 * cm))

    # ----- Fase 1 -----
    el.append(p("FASE 1 — Base Aeróbica (Semanas 1 a 4)", estilo_h2))
    fase1 = [
        [p("<b>Sem</b>", estilo_celula_negrito),
         p("<b>Intervalado (Ter ou Qua)</b>", estilo_celula_negrito),
         p("<b>Rodagem (Qui ou Sex)</b>", estilo_celula_negrito),
         p("<b>Longo (Domingo)</b>", estilo_celula_negrito)],
        [p("<b>1</b>", estilo_celula_centro),
         p("2 km aq + 6×(1' forte / 2' trote) + 1 km desq", estilo_celula),
         p("5 km Z2 contínuo", estilo_celula),
         p("8 km Z2", estilo_celula)],
        [p("<b>2</b>", estilo_celula_centro),
         p("2 km aq + 8×(1' forte / 2' trote) + 1 km desq", estilo_celula),
         p("6 km Z2", estilo_celula),
         p("10 km Z2", estilo_celula)],
        [p("<b>3</b>", estilo_celula_centro),
         p("2 km aq + 5×(2' Z4 / 2' trote) + 1 km desq", estilo_celula),
         p("6 km Z2 + 4 strides 100 m", estilo_celula),
         p("11 km Z2", estilo_celula)],
        [p("<b>4</b><br/><font size=7 color='#A02828'>deload</font>",
           estilo_celula_centro),
         p("2 km aq + 6×(1' forte / 2' trote)", estilo_celula),
         p("5 km Z2", estilo_celula),
         p("8 km Z2 (recuperativo)", estilo_celula)],
    ]
    t1 = Table(fase1, colWidths=[1.4 * cm, 6.5 * cm, 4.5 * cm, 4.4 * cm])
    t1.setStyle(estilo_tabela(len(fase1)))
    el.append(t1)
    el.append(Spacer(1, 0.4 * cm))

    # ----- Fase 2 -----
    el.append(p("FASE 2 — Construção (Semanas 5 a 8)", estilo_h2))
    fase2 = [
        [p("<b>Sem</b>", estilo_celula_negrito),
         p("<b>Intervalado</b>", estilo_celula_negrito),
         p("<b>Rodagem (com bloco de qualidade)</b>",
           estilo_celula_negrito),
         p("<b>Longo</b>", estilo_celula_negrito)],
        [p("<b>5</b>", estilo_celula_centro),
         p("2 km aq + 5×1000 m Z4 (rec 2') + 1 km desq", estilo_celula),
         p("8 km: 4 Z2 + 3 PMM + 1 Z2", estilo_celula),
         p("14 km Z2", estilo_celula)],
        [p("<b>6</b>", estilo_celula_centro),
         p("2 km aq + 6×800 m Z4–Z5 (rec 2') + 1 km desq", estilo_celula),
         p("8 km: 3 Z2 + 4 PMM + 1 Z2", estilo_celula),
         p("16 km Z2", estilo_celula)],
        [p("<b>7</b>", estilo_celula_centro),
         p("2 km aq + 4×1200 m Z4 (rec 2'30\") + 1 km desq",
           estilo_celula),
         p("9 km: 3 Z2 + 5 PMM + 1 Z2", estilo_celula),
         p("18 km (últimos 4 km em PMM)", estilo_celula)],
        [p("<b>8</b><br/><font size=7 color='#A02828'>deload</font>",
           estilo_celula_centro),
         p("2 km aq + 4×800 m Z4 (rec 2')", estilo_celula),
         p("6 km Z2 + 4 strides", estilo_celula),
         p("12 km Z2", estilo_celula)],
    ]
    t2 = Table(fase2, colWidths=[1.4 * cm, 6.5 * cm, 4.5 * cm, 4.4 * cm])
    t2.setStyle(estilo_tabela(len(fase2)))
    el.append(t2)
    el.append(Spacer(1, 0.4 * cm))

    # ----- Fase 3 -----
    el.append(p("FASE 3 — Pico Específico (Semanas 9 e 10)", estilo_h2))
    fase3 = [
        [p("<b>Sem</b>", estilo_celula_negrito),
         p("<b>Intervalado</b>", estilo_celula_negrito),
         p("<b>Rodagem</b>", estilo_celula_negrito),
         p("<b>Longo</b>", estilo_celula_negrito)],
        [p("<b>9</b>", estilo_celula_centro),
         p("2 km aq + 3×2000 m em PMM −10s/km (rec 3') + 1 km desq",
           estilo_celula),
         p("10 km: 4 Z2 + 5 PMM + 1 Z2", estilo_celula),
         p("<b>19 km</b> (12 Z2 + 6 PMM + 1 desq)", estilo_celula)],
        [p("<b>10</b>", estilo_celula_centro),
         p("2 km aq + 5×1000 m PMM −15s/km (rec 2') + 1 km desq",
           estilo_celula),
         p("10 km: 3 Z2 + 6 PMM + 1 Z2", estilo_celula),
         p("<b>21 km — simulação</b> (14 Z2 + 7 PMM)", estilo_celula)],
    ]
    t3 = Table(fase3, colWidths=[1.4 * cm, 6.5 * cm, 4.5 * cm, 4.4 * cm])
    t3.setStyle(estilo_tabela(len(fase3)))
    el.append(t3)
    el.append(Spacer(1, 0.4 * cm))

    # ----- Fase 4 -----
    el.append(p("FASE 4 — Polimento / Taper (Semanas 11 e 12)", estilo_h2))
    fase4 = [
        [p("<b>Sem</b>", estilo_celula_negrito),
         p("<b>Intervalado</b>", estilo_celula_negrito),
         p("<b>Rodagem</b>", estilo_celula_negrito),
         p("<b>Longo</b>", estilo_celula_negrito)],
        [p("<b>11</b>", estilo_celula_centro),
         p("2 km aq + 5×600 m PMM −20s/km (rec 90\") + 1 km desq",
           estilo_celula),
         p("7 km Z2 + 4 strides", estilo_celula),
         p("14 km (10 Z2 + 4 PMM)", estilo_celula)],
        [p("<b>12</b>", estilo_celula_centro),
         p("3 km Z2 + 4×400 m em ritmo de prova", estilo_celula),
         p("5 km Z2 leve + 4 strides curtos", estilo_celula),
         p("<b>PROVA — 21,1 km (Domingo 26/07)</b>", estilo_celula)],
    ]
    t4 = Table(fase4, colWidths=[1.4 * cm, 6.5 * cm, 4.5 * cm, 4.4 * cm])
    t4.setStyle(estilo_tabela(len(fase4)))
    el.append(t4)
    el.append(Spacer(1, 0.3 * cm))
    el.append(caixa_destaque(
        "<b>Antes de cada intervalado:</b> mobilidade dinâmica de "
        "quadril, panturrilha e tornozelo (10 min). "
        "<b>Após o BJJ:</b> pular qualquer corrida intensa no mesmo dia."
    ))

    # ===== 3. ROTAÇÃO DE TÊNIS =====
    el.append(PageBreak())
    el.append(p("3. Rotação de Tênis — Grafeno 3 vs Pegasus 39",
                estilo_h1))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    el.append(p(
        "<b>Princípio:</b> o Pegasus é seu cavalo de carga "
        "(drop 10 mm, espuma React, alta durabilidade). "
        "O Grafeno 3 é arma de corte (placa de carbono, espuma reativa, "
        "retorno de energia). Alternar evita carga repetitiva nos mesmos "
        "tendões e prepara o corpo para o calçado de prova.",
        estilo_corpo))
    el.append(Spacer(1, 0.3 * cm))

    rotacao = [
        [p("<b>Tênis</b>", estilo_celula_negrito),
         p("<b>% do Volume</b>", estilo_celula_negrito),
         p("<b>Quando usar</b>", estilo_celula_negrito)],
        [p("<b>Pegasus 39</b><br/><font size=8 color='#666'>"
           "(daily trainer)</font>", estilo_celula),
         p("≈ 80%", estilo_celula_centro),
         p("• Todas as rodagens base e longos em Z2 (Sem 1 a 8)<br/>"
           "• Todos os aquecimentos e desaquecimentos<br/>"
           "• Treinos pós-BJJ ou pós-turno noturno (proteção articular)",
           estilo_celula)],
        [p("<b>Grafeno 3</b><br/><font size=8 color='#666'>"
           "(carbon plate)</font>", estilo_celula),
         p("≈ 20%", estilo_celula_centro),
         p("• Intervalados longos a partir da Sem 5 "
           "(1000 m, 1200 m, 2000 m)<br/>"
           "• Blocos de PMM nas rodagens das Sem 7, 9 e 10<br/>"
           "• Longo simulação da Sem 10 (21 km)<br/>"
           "• <b>Dia da prova</b>", estilo_celula)],
    ]
    t_rot = Table(rotacao, colWidths=[3.2 * cm, 2.3 * cm, 11.3 * cm])
    t_rot.setStyle(estilo_tabela(len(rotacao)))
    el.append(t_rot)
    el.append(Spacer(1, 0.4 * cm))

    el.append(p("Regras inegociáveis", estilo_h3))
    el.append(bullets([
        "Nunca estreie o Grafeno 3 em treino com mais de 10 km sem ter "
        "feito ao menos 3 sessões progressivas com ele antes.",
        "Após sessão com placa, espere ≥ 48h até o próximo treino de "
        "qualidade — a sobrecarga em sóleo é maior.",
        "Se sentir <b>fisgada na panturrilha ou tendão de Aquiles</b>, "
        "volte ao Pegasus por 7 dias.",
    ]))

    # ===== 4. RECUPERAÇÃO =====
    el.append(PageBreak())
    el.append(p("4. Recuperação e Manejo de Fadiga", estilo_h1))
    el.append(p("Turnos 12h + Jiu-Jitsu + Musculação", estilo_h2))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    el.append(p(
        "A variável crítica do seu caso não é VO₂máx — é "
        "<b>gestão de carga total</b>. O turno noturno (04h) destrói "
        "recuperação hormonal; o BJJ adiciona estresse excêntrico em "
        "posteriores e core. O plano só funciona se a recuperação for "
        "tratada como <b>treino invisível</b>.",
        estilo_corpo))
    el.append(Spacer(1, 0.3 * cm))

    el.append(p("Distribuição semanal sugerida", estilo_h3))
    el.append(bullets([
        "<b>Dia pós-turno 04h →</b> corrida fica VETADA. Use para BJJ "
        "leve, mobilidade ou descanso total.",
        "<b>Dia pós-turno 16h →</b> ok para Rodagem ou Longo, desde que "
        "tenha dormido ≥ 6h.",
        "<b>Intervalado SEMPRE em dia limpo:</b> sem turno noturno nas "
        "24h anteriores e sem BJJ pesado nas 12h anteriores.",
    ]))

    el.append(p("Sono é treino", estilo_h3))
    el.append(bullets([
        "Mínimo 7h em dias de qualidade.",
        "Em dias de turno 04h, faça <b>soneca de 20 a 30 min</b> antes "
        "de entrar.",
        "Use o Garmin Body Battery: se acordar com valor &lt; 40, "
        "<b>trocar intervalado por rodagem leve</b> sem culpa.",
    ]))

    el.append(p("Sinais de alarme (red flags)", estilo_h3))
    alarmes = [
        [p("<b>Sinal</b>", estilo_celula_negrito),
         p("<b>Ação imediata</b>", estilo_celula_negrito)],
        [p("HRV em queda por 3 dias consecutivos", estilo_celula),
         p("Tirar o intervalado da semana", estilo_celula)],
        [p("FC de repouso 7+ bpm acima da média", estilo_celula),
         p("Cortar o longo pela metade", estilo_celula)],
        [p("Dor articular bilateral (joelho/canela)", estilo_celula),
         p("5 dias só de natação ou bike + reavaliar calçado",
           estilo_celula)],
    ]
    t_al = Table(alarmes, colWidths=[8 * cm, 8.5 * cm])
    t_al.setStyle(estilo_tabela(len(alarmes)))
    el.append(t_al)
    el.append(Spacer(1, 0.3 * cm))

    el.append(p("Protocolo de recuperação ativa", estilo_h3))
    el.append(bullets([
        "<b>Pós-longo:</b> 10 min de caminhada + alongamento estático "
        "de quadríceps, posteriores e panturrilha.",
        "<b>Pós-intervalado:</b> banho frio nas pernas (3 a 5 min) + "
        "reposição de carbo nos primeiros 30 min.",
        "<b>Pós-BJJ pesado:</b> liberação miofascial em adutores e "
        "lombar — protege a mecânica da pisada.",
        "<b>1 sessão de mobilidade de tornozelo por semana</b> "
        "(essencial para corredor que faz guarda).",
    ]))

    # ===== 5. VOLUME × FORÇA =====
    el.append(PageBreak())
    el.append(p("5. Estratégia: Volume × Manutenção de Força", estilo_h1))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    el.append(p(
        "Você <b>não vai perder massa nem força</b> se respeitar três "
        "regras: priorizar compostos pesados, reduzir volume acessório "
        "e separar estímulos.",
        estilo_corpo))
    el.append(Spacer(1, 0.3 * cm))

    el.append(p("Mantenha 2 sessões de musculação por semana "
                "durante todo o ciclo (não 3)", estilo_h3))
    musc = [
        [p("<b>Sessão</b>", estilo_celula_negrito),
         p("<b>Foco</b>", estilo_celula_negrito),
         p("<b>Exercícios principais</b>", estilo_celula_negrito)],
        [p("<b>A — Inferior focada</b>", estilo_celula),
         p("Força máxima de pernas", estilo_celula),
         p("Agachamento 4×4–6 + Stiff 3×6 + Panturrilha 4×8",
           estilo_celula)],
        [p("<b>B — Superior + posterior</b>", estilo_celula),
         p("Tração e empurrada + posterior cadeia", estilo_celula),
         p("Supino/Remada 4×5 + Barra fixa + Hip Thrust 3×8",
           estilo_celula)],
    ]
    t_m = Table(musc, colWidths=[4 * cm, 4.5 * cm, 8 * cm])
    t_m.setStyle(estilo_tabela(len(musc)))
    el.append(t_m)
    el.append(Spacer(1, 0.3 * cm))

    el.append(p("Regras de agendamento", estilo_h3))
    el.append(bullets([
        "<b>Nunca</b> treine perna pesada nas 24h antes do Longo ou "
        "Intervalado.",
        "Janela ideal de perna: <b>dia seguinte ao Longo</b> "
        "(já está cansado, recupera junto).",
        "BJJ conta como volume — em semanas de pico (9 e 10), "
        "reduza um rolling pesado.",
    ]))

    el.append(p("Progressão de volume — regra dos 10%", estilo_h3))
    el.append(bullets([
        "Volume sobe no máximo <b>10% por semana</b> durante 3 semanas "
        "→ 1 semana de deload (−25%).",
        "Esse padrão está embutido no cronograma "
        "(Sem 4, 8 e 11 são deloads).",
    ]))

    el.append(p("Estratégia nutricional integrada "
                "(alinhe com sua nutricionista)", estilo_h3))
    el.append(bullets([
        "Em dias de duplo estímulo (corrida + musculação): "
        "<b>+30 a 50 g de carbo</b> na refeição entre treinos.",
        "Em semanas de pico, não cortar carbo — "
        "<b>manter superávit calórico em dias de longo</b>.",
        "Proteína mantida em <b>1,8 a 2,0 g/kg</b> "
        "(≈ 120–132 g/dia) para preservar massa.",
    ]))

    el.append(p("Indicadores de que está perdendo força "
                "(e precisa intervir)", estilo_h3))
    el.append(bullets([
        "Queda &gt; 5% em carga de agachamento por 2 semanas seguidas "
        "→ reduzir 1 intervalado por mês.",
        "Perda de &gt; 1,5 kg em 3 semanas → ajustar caloria, "
        "não treino.",
    ]))

    # ===== CHECKPOINTS =====
    el.append(PageBreak())
    el.append(p("Checkpoints Obrigatórios", estilo_h1))
    el.append(HRFlowable(width="100%", thickness=1, color=COR_SECUNDARIA,
                         spaceBefore=2, spaceAfter=8))

    chk = [
        [p("<b>Semana</b>", estilo_celula_negrito),
         p("<b>Teste</b>", estilo_celula_negrito),
         p("<b>Métrica de sucesso</b>", estilo_celula_negrito)],
        [p("<b>4</b>", estilo_celula_centro),
         p("5 km contínuo em Z3", estilo_celula),
         p("Concluir sem subir para Z4", estilo_celula)],
        [p("<b>8</b>", estilo_celula_centro),
         p("10 km no PMM alvo", estilo_celula),
         p("Manter pace ± 5 s/km", estilo_celula)],
        [p("<b>10</b>", estilo_celula_centro),
         p("21 km simulação (sem placa nos primeiros 14 km)",
           estilo_celula),
         p("Concluir, FC controlada na Z3 nos últimos 7 km",
           estilo_celula)],
        [p("<b>12</b>", estilo_celula_centro),
         p("<b>PROVA OFICIAL — 26/07</b>", estilo_celula),
         p("Cruzar a linha <b>inteiro</b> — primeira meia é sobre "
           "completar bem, não cravar tempo", estilo_celula)],
    ]
    t_chk = Table(chk, colWidths=[1.6 * cm, 6.5 * cm, 8.4 * cm])
    t_chk.setStyle(estilo_tabela(len(chk)))
    el.append(t_chk)

    # ===== MENSAGEM FINAL =====
    el.append(Spacer(1, 0.7 * cm))
    el.append(caixa_destaque(
        "<b>Mensagem final.</b> Sua base de combate te dá uma vantagem "
        "absurda: VO₂ já decente, tolerância a desconforto altíssima, "
        "mecânica de quadril forte. O risco real não é o 21 km — é "
        "<b>subestimar a fadiga acumulada do turno + BJJ</b>. "
        "Respeite os deloads como respeita uma finalização: o adversário "
        "aqui é o overtraining, e ele não bate, ele estrangula no escuro. "
        "Treina inteligente e chega leve no dia 26. <b>Vamos.</b>",
        cor_fundo=colors.HexColor("#0B3D2E"),
        cor_borda=COR_SECUNDARIA,
    ))
    el[-1] = Table([[Paragraph(
        "<b>Mensagem final.</b> Sua base de combate te dá uma vantagem "
        "absurda: VO₂ já decente, tolerância a desconforto altíssima, "
        "mecânica de quadril forte. O risco real não é o 21 km — é "
        "<b>subestimar a fadiga acumulada do turno + BJJ</b>. "
        "Respeite os deloads como respeita uma finalização: o adversário "
        "aqui é o overtraining, e ele não bate, ele estrangula no escuro. "
        "Treina inteligente e chega leve no dia 26. <b>Vamos.</b>",
        ParagraphStyle("Final", parent=estilo_corpo,
                       textColor=colors.white,
                       fontSize=11, leading=15, alignment=TA_JUSTIFY)
    )]], colWidths=[16.5 * cm])
    el[-1].setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), COR_PRIMARIA),
        ("BOX", (0, 0), (-1, -1), 2, COR_SECUNDARIA),
        ("LEFTPADDING", (0, 0), (-1, -1), 14),
        ("RIGHTPADDING", (0, 0), (-1, -1), 14),
        ("TOPPADDING", (0, 0), (-1, -1), 12),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))

    return el


# ---------- Documento ----------
def gerar_pdf(saida="Plano_Meia_Maratona_12_Semanas.pdf"):
    doc = SimpleDocTemplate(
        saida, pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=2 * cm, bottomMargin=2 * cm,
        title="Plano de Treino — Meia Maratona 21 km",
        author="Treinador especialista",
        subject="Plano de 12 semanas para primeira meia maratona",
    )

    elementos = []
    elementos.append(Spacer(1, 0.1 * cm))
    elementos.append(PageBreak())
    elementos.extend(construir_conteudo())

    def primeira_pagina(canv, doc):
        capa(canv, doc)

    doc.build(
        elementos,
        onFirstPage=primeira_pagina,
        onLaterPages=cabecalho_rodape,
    )
    print(f"PDF gerado: {saida}")


if __name__ == "__main__":
    gerar_pdf()
