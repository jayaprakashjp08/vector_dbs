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
    # print(f"chuncks : {chuncks}")
    return chuncks

def store_to_vector_database(chuncks):
    for chunck in chuncks:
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
    final_result = []
    results = collection.get(
        include=["documents", "embeddings"]
    )
    # print(f"results : {results}")
    for i, doc in enumerate(results["ids"]):
        # print(i, results["documents"][i])
        final_result.append({i, results["documents"][i], results["embeddings"][i]})

    print(final_result)




text = input("Enter Your Paragraph or Document:")
words = text.split()
chunck_size = int(input("Enter Chunck Size:"))
overlap = int(input("Enter Overlap:"))
# print(f"Words : {words}")
chuncks = chunck_text(words, chunck_size, overlap)
store_to_vector_database(chuncks)
get_chuncks()

