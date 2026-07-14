import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="./my-vector-db")

collection = client.get_or_create_collection("documents")


def chunck_text(text, chunck_size, overlap):
    start = 0
    end = 0
    chuncks=[]
    while start < len(text):
        end = start + chunck_size
        chunck=text[start:end]
        chuncks.append(chunck)
        start += chunck_size - overlap
    print("\n")
    print(f"chuncks : {chuncks}")
    return chuncks

def store_to_vector_database(chuncks):
    for chunck in chucnks:
        embedding = model.encode(chunck).tolist()
        id = str(collection.count() + 1)
        print(f"Chuck : {id}")
        collection.add(
            ids = [id],
            embeddings=[embedding],
            documents= [chunck]
        )
        
    print("Chuncks Stored Successfully")

def get_chuncks():
    results = collection.get(
        include=["documents", "embeddings"]
    )
    print(f"results : {results}")



text = input("Enter Your Paragraph or Document:")
words = text.split()
chunck_size = int(input("Enter Chunck Size:"))
overlap = int(input("Enter Overlap:"))
print(f"Words : {words}")
chucnks = chunck_text(words, chunck_size, overlap)
store_to_vector_database(chucnks)
get_chuncks()

