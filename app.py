import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI, OpenAIEmbeddings


os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
load_dotenv()


SCENARIO_NAME = "Varejo de e-commerce: vazamento de dados"
DEFAULT_USER_PROFILE = "Equipe jurídica e SAC"
DEFAULT_PAIN = (
    "Responder rapidamente clientes e gestores sem errar prazos, obrigações legais "
    "ou tom de comunicação."
)
DEFAULT_QUESTIONS = [
    "Quais procedimentos devem ser executados assim que o vazamento for confirmado?",
    "Quando e como os clientes devem ser comunicados?",
    "Quais informações devem ser registradas para demonstrar conformidade com a LGPD?",
    "Que respostas o SAC pode dar para clientes preocupados com seus dados?",
]


PROMPT_TEMPLATE = """
Voce e um assistente RAG de consultoria em crise.
Responda em portugues do Brasil, com tom claro, objetivo e empatico.
Use exclusivamente o contexto recuperado dos documentos.
Se a resposta nao estiver nos documentos, diga que nao ha informacao suficiente
e sugira qual documento ou area responsavel deve ser consultada.

Cenario: {scenario}
Usuario final: {user_profile}
Dor principal: {pain}

Contexto:
{context}

Pergunta: {question}

Resposta:
"""


def build_chain(uploaded_files, scenario_name, user_profile, pain, provider, chat_model, embedding_model):
    documents = []

    with tempfile.TemporaryDirectory() as tmpdir:
        for uploaded_file in uploaded_files:
            safe_name = Path(uploaded_file.name).name
            file_path = Path(tmpdir) / safe_name
            file_path.write_bytes(uploaded_file.getbuffer())
            documents.extend(PyMuPDFLoader(str(file_path)).load())

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n", ".", " ", ""],
    )
    chunks = splitter.split_documents(documents)

    if provider == "Ollama local":
        from langchain_ollama import ChatOllama, OllamaEmbeddings

        embeddings = OllamaEmbeddings(model=embedding_model)
        llm = ChatOllama(model=chat_model, temperature=0)
    else:
        embeddings = OpenAIEmbeddings(model=embedding_model)
        llm = ChatOpenAI(model=chat_model, temperature=0)

    vectorstore = FAISS.from_documents(chunks, embeddings)
    retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 4})

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        partial_variables={
            "scenario": scenario_name,
            "user_profile": user_profile,
            "pain": pain,
        },
        template=PROMPT_TEMPLATE,
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True,
    )


st.set_page_config(page_title="Protótipo RAG de Consultoria em Crise", layout="wide")

st.title("Protótipo RAG de Consultoria em Crise")
st.caption("Chatbot para consultar documentos internos e apoiar decisões sob pressão.")

with st.sidebar:
    st.header("Planejamento")
    st.markdown(f"**Cenario:** {SCENARIO_NAME}")
    user_profile = st.text_input("Usuario final", value=DEFAULT_USER_PROFILE)
    pain = st.text_area("Dor principal", value=DEFAULT_PAIN, height=120)

    st.subheader("Perguntas-chave")
    key_questions = []
    for i, question in enumerate(DEFAULT_QUESTIONS, start=1):
        key_questions.append(st.text_input(f"Pergunta {i}", value=question))

    st.header("Modelo")
    provider = st.selectbox("Provedor", ["OpenAI", "Ollama local"])
    if provider == "OpenAI":
        chat_model = st.text_input("Modelo de chat", value="gpt-4o-mini")
        embedding_model = st.text_input("Modelo de embeddings", value="text-embedding-3-small")
    else:
        chat_model = st.text_input("Modelo de chat", value="mistral")
        embedding_model = st.text_input("Modelo de embeddings", value="nomic-embed-text")
        st.caption("Requer Ollama instalado e os modelos baixados localmente.")

if provider == "OpenAI" and not os.getenv("OPENAI_API_KEY"):
    st.error("Configure a variavel OPENAI_API_KEY em um arquivo .env antes de usar o modo OpenAI.")
    st.stop()

uploaded_files = st.file_uploader(
    "Envie os PDFs fornecidos pelo professor",
    type=["pdf"],
    accept_multiple_files=True,
)

if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None

if uploaded_files:
    if st.button("Processar documentos", type="primary"):
        with st.spinner("Lendo PDFs, criando chunks, embeddings e indice FAISS..."):
            st.session_state.rag_chain = build_chain(
                uploaded_files,
                SCENARIO_NAME,
                user_profile,
                pain,
                provider,
                chat_model,
                embedding_model,
            )
        st.success("Documentos processados. O chatbot esta pronto para responder.")

left, right = st.columns([0.42, 0.58], gap="large")

with left:
    st.subheader("Resumo para o pitch")
    st.markdown(f"**Cenario:** {SCENARIO_NAME}")
    st.markdown(f"**Usuario final:** {user_profile}")
    st.markdown(f"**Dor principal:** {pain}")
    st.markdown("**Perguntas que o MVP deve responder:**")
    for question in key_questions:
        if question.strip():
            st.markdown(f"- {question}")

with right:
    st.subheader("Demonstração do chatbot")
    selected_question = st.selectbox(
        "Escolha uma pergunta-chave ou digite outra abaixo",
        [q for q in key_questions if q.strip()] or ["Explique o procedimento principal da crise."],
    )
    custom_question = st.text_input("Pergunta personalizada")
    question = custom_question.strip() or selected_question

    if st.button("Perguntar ao RAG") and question:
        if st.session_state.rag_chain is None:
            st.warning("Processe os documentos antes de perguntar.")
        else:
            with st.spinner("Buscando trechos relevantes e gerando resposta..."):
                result = st.session_state.rag_chain.invoke({"query": question})

            st.markdown("### Resposta")
            st.write(result["result"])

            with st.expander("Fontes recuperadas"):
                for index, doc in enumerate(result["source_documents"], start=1):
                    source = Path(doc.metadata.get("source", "documento")).name
                    page = doc.metadata.get("page")
                    page_label = f"pagina {page + 1}" if isinstance(page, int) else "pagina nao informada"
                    st.markdown(f"**Fonte {index}: {source}, {page_label}**")
                    st.write(doc.page_content)
