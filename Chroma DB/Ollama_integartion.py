import chromadb
from sentence_transformers import SentenceTransformer
import os
from docx import Document
from ollama import Client

#HARITHA sap abap resume.docx
model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="my-vector-db")
collection = client.get_or_create_collection("documents")
file_formats = ['.pdf', '.doc', '.docx', '.txt', '.text']

def read_doc(file):
    # A paragraph is not determined by a period (.) or by sentence length.
    # A paragraph is created when the user presses Enter in Microsoft Word.
    
    document = Document(file)
    text = []
    for paragraph in document.paragraphs:
        print(paragraph.text)
        text.append(paragraph.text) #list of text
    
    text = " ".join(text) # Single text (merge list of text)
    words = text.split()
    print(words)
    return words

def get_file_details(file_path):
    filename, extension = os.path.splitext(file_path) # will return file name and extection details as tuple ('HARITHA sap abap resume', '.docx') 
    print(f"Filename : {filename}")
    print(f"Extension : {extension}")
    if extension not in file_formats:
        raise Exception("Unsupport File Format")
    if extension == '.doc' or extension == '.docx':
        print("Reading doc file")
        words = read_doc(file_path)
    return words

def chunk_text(text, chunck_size=20, overlap=5):
    start=0
    end=0
    chuncks = []
    id = 0
    print(f"Text Length : {len(text)}")
    while start < len(text):
        print(f"Chunck {id + 1}")
        id += 1
        end = start + chunck_size
        chunck = text[start:end]
        start += chunck_size - overlap
        chunck = " ".join(chunck)
        chuncks.append(chunck)

    print(chuncks)
    return chuncks

def store_chuncks(chuncks):
    for chunck in chuncks:
        embedding = model.encode(chunck).tolist()
        id = str(collection.count() + 1)
        collection.add(
            ids = [id],
            embeddings=[embedding],
            documents=[chunck]
        )

    result = collection.get(include=["documents", "embeddings"])
    final_result = []
    for i, id in enumerate(result["ids"]):
        dict = {
            "id": i,
            "document": result["documents"][i],
            "embedding": result["embeddings"][i]
        }
        final_result.append(dict)

    print(final_result)

def search(query):
    query_embedding = model.encode(query).tolist()

    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    context = "\n\n".join(result["documents"][0])
    # print(context)
    return context
    # for i, doc in enumerate(result["documents"][0]):
    #     print(f"{doc} and distance is {result['distances'][0][i]}")

def ollama_integration(context, query):
    ollama_client = Client()
    response = ollama_client.chat(
        model= "llama3.2",
        messages=[
                        {
                "role": "system",
                "content": (
                    "You are a resume assistant. "
                    "Answer ONLY using the provided context. "
                    "Do not make up information."
                )
            },
            {
                "role": "user",
                "content": f""" 
    Context : {context}
    Question : {query}
"""
            }
        ]

    )

    print(response["message"]["content"])


# file_path = input("Document Path : ")
option = input("Enter Option: ")
if(option == 'add'):
    file_path = r"C:\Users\harin\OneDrive\Documents\Projects\vector_dbs\Files\HARITHA sap abap resume.docx"
    words = get_file_details(file_path)
    chunck_text = chunk_text(words)
    store_chuncks(chunck_text)
elif option == 'search':
    while True:
        query = input("Enter Query: ")
        if query == "exit":
            break
        result = search(query)
        ollama_integration(result, query)

# Delete collection
# client.delete_collection("documents")
# print("done")