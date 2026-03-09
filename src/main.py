import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from langchain.text_splitter import CharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# O LangChain vai encontrar a GOOGLE_API_KEY automaticamente

def processar_pdf(pdf_path):
    # Extração de texto
    reader = PdfReader(pdf_path)
    raw_text = ''
    for page in reader.pages:
        content = page.extract_text()
        if content:
            raw_text += content

    # Chunking: Dividindo o texto para não estourar o limite de tokens
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_text(raw_text)

    # Criando Embeddings e Armazenando no FAISS (Busca Vetorial)
    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = FAISS.from_texts(chunks, embeddings)
    
    return vector_store

def chatbot():
    print("--- Iniciando Chatbot de PDFs ---")
    pdf_input = "inputs/artigo_oximolise.pdf" # Caminho do seu arquivo
    db = processar_pdf(pdf_input)
    
    model = ChatGoogleGenerativeAI(model="gemini-pro", temperature=0.3)
    chain = load_qa_chain(model, chain_type="stuff")

    while True:
        pergunta = input("\nVocê: ")
        if pergunta.lower() in ['sair', 'exit', 'quit']:
            break
            
        # Busca por similaridade no banco vetorial
        docs = db.similarity_search(pergunta)
        
        # Resposta baseada APENAS no contexto do PDF
        response = chain.run(input_documents=docs, question=pergunta)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    chatbot()