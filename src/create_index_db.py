# load in the documents
from llama_index.core import SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import VectorStoreIndex
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

documents3 = SimpleDirectoryReader("./content/data_education", required_exts=[".pdf"]).load_data(
    show_progress=True
)

text_splitter = SentenceSplitter(chunk_size=800, chunk_overlap=150)


# embeddings
embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
embeddings_folder = "./content/embedding_model/"
embeddings = HuggingFaceEmbedding(
    model_name=embedding_model, cache_folder=embeddings_folder
)

# create vector database
vector_index3 = VectorStoreIndex.from_documents(
    documents3, transformations=[text_splitter], embed_model=embeddings
)
#store database
vector_index3.storage_context.persist(persist_dir="./content/vector_index3")