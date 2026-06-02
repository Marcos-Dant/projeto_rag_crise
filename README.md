# Protótipo RAG: Crise de Vazamento de Dados em E-commerce

Este projeto atende à dinâmica "Consultoria em Crise": um MVP de chatbot RAG capaz de consultar PDFs fornecidos pelo professor e responder perguntas críticas sobre um vazamento de dados em uma empresa de e-commerce.

## O que o app faz

- Recebe um ou mais PDFs.
- Divide os documentos em trechos menores.
- Cria embeddings com OpenAI.
- Indexa os trechos em FAISS.
- Recupera os trechos mais relevantes para cada pergunta.
- Gera uma resposta com base apenas nos documentos enviados.
- Mostra as fontes recuperadas para sustentar a resposta.
- Permite usar OpenAI ou, como complemento das aulas, Ollama local com Mistral.

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Crie um arquivo `.env` na raiz do projeto:

```bash
OPENAI_API_KEY=sua_chave_aqui
```

3. Rode o Streamlit:

```bash
streamlit run app.py
```

4. Abra o endereço exibido no terminal, envie os PDFs da crise e clique em `Processar documentos`.

## Opcional: rodar com Ollama local

Nas aulas, o professor comentou que o exemplo com OpenAI poderia ser adaptado para uma LLM local, como Mistral no Ollama. O app já tem essa opção no menu lateral.

1. Instale o Ollama.
2. Baixe os modelos:

```bash
ollama pull mistral
ollama pull nomic-embed-text
```

3. No app, escolha `Ollama local` em `Provedor`.

Use OpenAI se quiser simplicidade e menor chance de erro na apresentação. Use Ollama se quiser destacar privacidade e execução local.

## Roteiro de uso na apresentação

1. Explique o cenário: e-commerce com vazamento de dados de clientes.
2. Explique quem é o usuário final e qual dor ele tem.
3. Mostre as perguntas-chave definidas para o SAC e jurídico.
4. Faça upload dos PDFs do professor.
5. Processe os documentos.
6. Faça uma ou duas perguntas críticas.
7. Abra "Fontes recuperadas" para mostrar que a resposta foi baseada nos documentos.

## Por que RAG é adequado

Em uma crise, a equipe precisa responder rápido, mas sem inventar informações. O RAG combina busca nos documentos com geração de texto: primeiro encontra trechos relevantes, depois usa o modelo para formular uma resposta clara. Isso reduz alucinação, facilita rastreabilidade e permite atualizar a base apenas trocando ou adicionando documentos.

## Pontos complementares das aulas

- O trabalho deve aplicar a mesma técnica, mas com domínio de negócio diferente para cada grupo.
- A escolha do modelo deve considerar privacidade, qualidade, custo e latência.
- O professor reforçou o uso de chunks para lidar com documentos grandes e buscar apenas os trechos relevantes.
- A entrega/apresentação precisa mostrar uma aplicação funcional e o resultado produzido.
- Em uma aula, foi dito que as entregas podem ser feitas em grupo, mas a submissão pode ser individualizada, no nome/CPF de cada aluno.
