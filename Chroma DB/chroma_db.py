import chromadb
from sentence_transformers import SentenceTransformer

# Load Embedding Model
model = SentenceTransformer("all-MiniLM-L6-v2")
print(model)

# Create chroma db database
client = chromadb.PersistentClient(path="./my-vector-db")

# Delete collection
# client.delete_collection("documents")

# Create Collection
collection = client.get_or_create_collection("documents")

while True:
    option = input("Enter option:" )
    if option.lower() == 'exit':
        break
    if option.lower() == 'add':
        text = input("Enter text:" )
        # Convert text to vector
        embedding = model.encode(text).tolist()

        id = str(collection.count()+1)
        # Store in vector database
        collection.add(
            ids=[id],
            documents=[text],
            embeddings=[embedding]
        )

        print("\nText stored in vector database successfull")
        print(f"Vector Dimensions : {len(embedding)}")

        result = collection.get(
            ids=[id],
            include=["documents", "embeddings"]
        )

        print(f"result : {result}")
    
    if option.lower() == 'search':
        query = input("Enter Query:")
        embedding = model.encode(query)
        result = collection.query(
           query_embeddings=[embedding],
           n_results=2
        )

        print(f"Semantic Search Result: {result}")
        for i, doc in enumerate(result["documents"][0]):
            print(f"{doc} and distance is {result["distances"][0][i]}")
        # for i, doc in enumerate(result["documents"][0]): 
        #     distance = result["distances"][0][i] 
        #     print(f"{i+1}. {doc}") 
        #     print(f"Distance: {distance}") 
        #     print()