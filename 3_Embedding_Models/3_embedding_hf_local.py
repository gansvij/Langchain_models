from langchain_huggingface import HuggingFaceEmbeddings
import os

os.environ['HF_HOME'] = "F:/Huggingface_cache"

embedding = HuggingFaceEmbeddings(model_name ='sentence-transformers/all-MiniLM-L6-v2')

document = [
    "Delhi is the capital of India"
    "Kolkatta is the capital of West Bengal"
    "Chennai is the capital of Tamilnadu"
    ]

result = embedding.embed_documents(document)

print(str(result))