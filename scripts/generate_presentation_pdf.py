from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "apresentacao_rag.pdf"


styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        name="CoverTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=25,
        leading=30,
        textColor=colors.HexColor("#12355B"),
        spaceAfter=14,
    )
)
styles.add(
    ParagraphStyle(
        name="Section",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        textColor=colors.HexColor("#12355B"),
        spaceBefore=8,
        spaceAfter=8,
    )
)
styles.add(
    ParagraphStyle(
        name="Sub",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=colors.HexColor("#1D5C63"),
        spaceBefore=8,
        spaceAfter=5,
    )
)
styles.add(
    ParagraphStyle(
        name="BodyNice",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=10.2,
        leading=14,
        alignment=TA_LEFT,
        spaceAfter=6,
    )
)
styles.add(
    ParagraphStyle(
        name="BulletNice",
        parent=styles["BodyNice"],
        leftIndent=14,
        firstLineIndent=-8,
        spaceAfter=4,
    )
)
styles.add(
    ParagraphStyle(
        name="Callout",
        parent=styles["BodyNice"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#12355B"),
        backColor=colors.HexColor("#EAF2F4"),
        borderColor=colors.HexColor("#B9D6DB"),
        borderWidth=0.5,
        borderPadding=7,
        spaceBefore=6,
        spaceAfter=8,
    )
)


def p(text, style="BodyNice"):
    return Paragraph(text, styles[style])


def bullet(text):
    return p(f"- {text}", "BulletNice")


def table(rows, widths):
    data = [[Paragraph(str(cell), styles["BodyNice"]) for cell in row] for row in rows]
    tbl = Table(data, colWidths=widths, hAlign="LEFT")
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#EAF2F4")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#12355B")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B8C7CC")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return tbl


story = []
story.append(p("Protótipo RAG de Consultoria em Crise", "CoverTitle"))
story.append(
    p(
        "Material de apresentação para a dinâmica: construção de um chatbot RAG capaz de consultar documentos e apoiar uma equipe em situação de crise."
    )
)
story.append(Spacer(1, 0.4 * cm))
story.append(
    p(
        "Entrega do projeto: app Streamlit em Python, integração com LangChain, embeddings OpenAI, índice FAISS e respostas com fontes consultadas.",
        "Callout",
    )
)
story.append(p("Cenário sugerido para demonstrar:", "Sub"))
story.append(bullet("Varejo de e-commerce sofreu um vazamento de dados de clientes."))
story.append(bullet("Usuário final: equipe jurídica e SAC."))
story.append(bullet("Dor principal: responder rápido, com precisão e sem inventar orientações fora dos documentos."))
story.append(
    p(
        "Se o professor entregar outro cenário, troque o cenário no menu lateral do app e ajuste as perguntas-chave antes da demonstração."
    )
)

story.append(PageBreak())
story.append(p("1. O que falar no começo", "Section"))
story.append(
    p(
        "Fala sugerida: 'Nosso grupo atuou como uma squad de consultoria em IA. A empresa fictícia está em crise e precisa responder dúvidas internas com segurança. O problema não é só gerar texto bonito: é responder com base nos documentos corretos, em pouco tempo e com rastreabilidade.'"
    )
)
story.append(p("Pontos que precisam aparecer:", "Sub"))
story.append(bullet("Qual crise o grupo escolheu."))
story.append(bullet("Quem é o usuário final do chatbot."))
story.append(bullet("Qual dor esse usuário tem durante a crise."))
story.append(bullet("Quais perguntas críticas o MVP precisa responder."))

story.append(p("2. Perguntas-chave para o MVP", "Section"))
story.append(
    table(
        [
            ["Pergunta", "Por que ela importa"],
            [
                "Quais procedimentos devem ser executados assim que o vazamento for confirmado?",
                "Ajuda a equipe a priorizar ações imediatas e reduzir improviso.",
            ],
            [
                "Quando e como os clientes devem ser comunicados?",
                "Evita falhas de comunicação e desalinhamento com obrigações legais.",
            ],
            [
                "Quais registros demonstram conformidade com a LGPD?",
                "Cria evidência para auditoria, jurídico e gestão da crise.",
            ],
            [
                "Que respostas o SAC pode dar aos clientes?",
                "Padroniza o atendimento e mantém tom empático.",
            ],
        ],
        [7 * cm, 8 * cm],
    )
)

story.append(PageBreak())
story.append(p("3. Como a solução funciona", "Section"))
story.append(
    p(
        "Explique o fluxo em linguagem simples: primeiro o app lê os PDFs, depois divide o conteúdo em pedaços menores, transforma os trechos em embeddings, salva esses vetores em um índice FAISS e, quando alguém pergunta, busca os trechos mais parecidos antes de chamar o modelo de linguagem."
    )
)
story.append(p("Fluxo técnico:", "Sub"))
for item in [
    "Upload dos PDFs fornecidos pelo professor.",
    "Leitura dos documentos com PyMuPDFLoader.",
    "Divisão em chunks com sobreposição para preservar contexto.",
    "Criação de embeddings com OpenAI.",
    "Busca semântica no FAISS.",
    "Geração da resposta com ChatOpenAI usando apenas os trechos recuperados.",
    "Exibição das fontes recuperadas para justificar a resposta.",
]:
    story.append(bullet(item))

story.append(p("Fala sugerida:", "Sub"))
story.append(
    p(
        "'A parte mais importante é que o modelo não responde só de memória. Ele primeiro recupera evidências nos documentos da empresa e usa esses trechos como contexto. Isso é essencial em crise porque precisamos de precisão, fonte e consistência.'"
    )
)

story.append(PageBreak())
story.append(p("4. Demonstração em sala", "Section"))
story.append(
    table(
        [
            ["Tempo", "O que fazer", "O que falar"],
            [
                "0:00-0:30",
                "Abrir o app e mostrar o cenário.",
                "Nosso usuário é o jurídico/SAC e a dor é responder com rapidez e segurança.",
            ],
            [
                "0:30-1:00",
                "Mostrar as perguntas-chave na lateral.",
                "Essas perguntas foram definidas antes do código, pensando no usuário final.",
            ],
            [
                "1:00-2:10",
                "Enviar PDFs, processar e perguntar 1 ou 2 dúvidas críticas.",
                "O app busca nos documentos e gera uma resposta objetiva.",
            ],
            [
                "2:10-2:40",
                "Abrir 'Fontes recuperadas'.",
                "Aqui mostramos rastreabilidade: quais trechos sustentaram a resposta.",
            ],
            [
                "2:40-3:00",
                "Fechar com o diferencial do RAG.",
                "RAG reduz alucinação e permite atualizar a base trocando os documentos.",
            ],
        ],
        [2.2 * cm, 5.7 * cm, 7.1 * cm],
    )
)

story.append(p("Perguntas prontas para demonstrar:", "Sub"))
story.append(bullet("Quais são os primeiros passos recomendados depois da confirmação da crise?"))
story.append(bullet("Como o SAC deve responder a um cliente afetado?"))

story.append(PageBreak())
story.append(p("5. O que você precisa saber para responder perguntas", "Section"))
story.append(p("RAG", "Sub"))
story.append(
    p(
        "RAG significa Retrieval-Augmented Generation. É uma técnica em que o sistema recupera trechos relevantes de uma base de conhecimento e usa esses trechos para gerar uma resposta."
    )
)
story.append(p("Embeddings", "Sub"))
story.append(
    p(
        "Embeddings são representações numéricas de textos. Textos com sentidos parecidos ficam próximos no espaço vetorial, permitindo busca semântica."
    )
)
story.append(p("FAISS", "Sub"))
story.append(
    p(
        "FAISS é o banco vetorial usado no protótipo. Ele permite encontrar rapidamente os chunks mais semelhantes à pergunta."
    )
)
story.append(p("Chunks", "Sub"))
story.append(
    p(
        "Chunks são pedaços menores do documento. Eles facilitam a recuperação de contexto específico em vez de mandar o PDF inteiro para o modelo."
    )
)
story.append(p("Limitações honestas", "Sub"))
story.append(bullet("A qualidade depende dos PDFs enviados. Documento incompleto gera resposta incompleta."))
story.append(bullet("O app é um MVP para a dinâmica, não um sistema de produção."))
story.append(bullet("Em produção, seriam necessários controle de acesso, logs, avaliação de respostas e revisão humana."))

story.append(PageBreak())
story.append(p("6. Fechamento do pitch", "Section"))
story.append(
    p(
        "Fala final sugerida: 'O diferencial do nosso protótipo é transformar documentos internos em um canal de consulta rápido e rastreável. Em uma crise, isso ajuda as equipes a responderem com empatia, alinhamento e base documental. O RAG foi crucial porque combina a flexibilidade de um chatbot com a segurança de consultar fontes específicas.'"
    )
)
story.append(p("Checklist antes de apresentar", "Sub"))
for item in [
    "Instalar dependências com pip install -r requirements.txt.",
    "Conferir se o arquivo .env tem OPENAI_API_KEY.",
    "Separar os PDFs do cenário.",
    "Testar duas perguntas-chave antes da aula.",
    "Na apresentação, sempre mostrar as fontes recuperadas.",
]:
    story.append(bullet(item))

story.append(PageBreak())
story.append(p("7. Complementos encontrados nas aulas", "Section"))
story.append(
    p(
        "Ao revisar as aulas de 28/04/2026, 05/05/2026 e 12/05/2026, apareceram pontos que reforçam o projeto e ajudam a apresentação."
    )
)
story.append(p("O que complementar no discurso:", "Sub"))
for item in [
    "Cada grupo deve aplicar a mesma técnica em um domínio de negócio diferente.",
    "A escolha da LLM deve considerar privacidade, qualidade, custo e latência.",
    "O RAG usa chunks para dividir documentos grandes e buscar apenas os trechos relevantes.",
    "A busca é semântica: o sistema procura o trecho com maior similaridade com a pergunta.",
    "O projeto pode destacar que usa OpenAI por simplicidade, mas também aceita Ollama local como alternativa.",
]:
    story.append(bullet(item))

story.append(p("Sobre entrega e prazo:", "Sub"))
story.append(
    p(
        "Nos três vídeos revisados não apareceu uma data exata de entrega para este projeto RAG. O que apareceu foi a orientação de que atividades podem ter uma semana de prazo e que as entregas/apresentações podem ser individualizadas, no nome/CPF de cada aluno. Portanto, confirme a data final no AVA, grupo da turma ou com o professor."
    )
)

story.append(p("Fala curta para usar:", "Sub"))
story.append(
    p(
        "'Além de seguir o enunciado, ajustamos o protótipo para refletir pontos das aulas: domínio de negócio específico, chunks, busca semântica, fontes recuperadas e escolha consciente do modelo, avaliando custo, privacidade, qualidade e latência.'"
    )
)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#66767C"))
    canvas.drawString(2 * cm, 1.2 * cm, "Protótipo RAG de Consultoria em Crise")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Página {doc.page}")
    canvas.restoreState()


doc = SimpleDocTemplate(
    str(OUT),
    pagesize=A4,
    rightMargin=2 * cm,
    leftMargin=2 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm,
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
