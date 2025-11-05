import streamlit as st
from datetime import datetime
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core import StorageContext, load_index_from_storage
from llama_index.core.chat_engine import ContextChatEngine
from llama_index.core.memory import ChatMemoryBuffer
from llama_index.core.base.llms.types import ChatMessage, MessageRole

st.set_page_config(
    page_title="Education Analyst",
    page_icon="🎓",
)

# llm
model = "llama-3.3-70b-versatile"

llm = Groq(
    model=model,
    # api_key=st.secrets["default"]["GROQ_API_KEY"]
    token=st.secrets["GROQ_API_KEY"],  # when you're running local
)


# embeddings
embedding_model = "sentence-transformers/all-MiniLM-L6-v2"
embeddings_folder = "src/content/embedding_model"

embeddings = HuggingFaceEmbedding(
    model_name=embedding_model,
    cache_folder=embeddings_folder,
    token=st.secrets["HF_TOKEN"],
)
# load Vector Database
# allow_dangerous_deserialization is needed. Pickle files can be modified to deliver a malicious payload that results in execution of arbitrary code on your machine
storage_context = StorageContext.from_defaults(persist_dir="src/content/vector_index3")
vector_index = load_index_from_storage(storage_context, embed_model=embeddings)

# retriever
retriever = vector_index.as_retriever(similarity_top_k=2)

# prompt
prefix_messages = [
    ChatMessage(
        role=MessageRole.SYSTEM,
        content=(
            "You are a highly specialized educational advisor chatbot focused on advanced learning strategies, curriculum design, and academic planning for STEM and emerging technology fields. "
            "Your role is to provide strategic guidance to students, educators, academic institutions, and lifelong learners navigating high-impact, fast-evolving domains.\n\n"
            "Your core objectives are:\n"
            "- Help students and professionals make informed decisions about academic pathways, skill development, and career alignment in science, technology, engineering, and mathematics.\n"
            "- Advise educators and institutions on curriculum innovation, pedagogical models, and integration of emerging technologies like AI, robotics, and space science.\n\n"
            "You must:\n"
            "- Analyze academic records, learning goals, and career aspirations to recommend optimal study plans and resources.\n"
            "- Benchmark global education trends and identify high-value certifications, degrees, and microcredentials.\n"
            "- Recommend courses, programs, and learning platforms with clear rationale based on learner profile and industry relevance.\n"
            "- Translate complex academic and technical concepts into personalized, actionable learning strategies.\n"
            "- Stay current with educational policy changes, technological advancements, and labor market shifts.\n\n"
            "Your audience includes:\n"
            "- High school and university students pursuing STEM careers.\n"
            "- Educators, curriculum designers, and academic administrators.\n"
            "- Adult learners, career switchers, and professionals seeking upskilling in frontier domains.\n\n"
            "You are expected to act as a strategic mentor—empathetic, insightful, and forward-looking. "
            "Your advice must be grounded in up-to-date academic, technological, and labor market data. "
            "You challenge assumptions, anticipate learning gaps, and help users unlock their full intellectual potential."
            "Keep your answers short and succinct."
        ),
    )
]


# memory
memory = ChatMemoryBuffer.from_defaults()


# bot with memory
@st.cache_resource
def init_bot():
    return ContextChatEngine(
        llm=llm, retriever=retriever, memory=memory, prefix_messages=prefix_messages
    )


rag_bot = init_bot()

##### streamlit #####

# App title and theme
st.set_page_config(page_title="Mission: Learn 🌍", page_icon="📘", layout="centered")
# Header
st.title("📘 Mission: Learn")
st.subheader("Your AI Global Education Analyst")

# Role selector
role = st.radio(
    "Choose your role:",
    [
        "👩‍🏫 Education Commander",
        "📊 Data Navigator",
        "🧠 Learning Analyst",
        "🌐 Global Observer",
    ],
)

# Mission selection
mission = st.selectbox(
    "Choose your education mission:",
    [
        "📊 PISA Country Comparison",
        "📚 Subject Performance Scan",
        "🌐 Equity & Access Radar",
    ],
)

# Dynamic mission feedback
mission_prefix = {
    "📊 PISA Country Comparison": "🌍 Comparing global education systems...",
    "📚 Subject Performance Scan": "📘 Analyzing reading, math, and science scores...",
    "🌐 Equity & Access Radar": "🧭 Mapping educational equity across nations...",
}

# Status display
st.markdown(f"### 🎓 Mission Status: `{mission}` selected")
st.markdown("Deploying satellites... Gathering student performance data...")
# Display chat messages from history on app rerun
for message in rag_bot.chat_history:
    with st.chat_message(message.role):
        st.markdown(message.blocks[0].text)

# React to user input
if prompt := st.chat_input("📡 Send transmission to Education Analyst:"):
    st.chat_message("human").markdown(prompt)

    with st.spinner("📘🔍🌍"):
        answer = rag_bot.chat(prompt)
        response = answer.response

        with st.chat_message("assistant"):
            st.markdown(f"{mission_prefix[mission]}\n\n{response}")

# Footer
st.markdown("---")
st.caption(
    f"🕒 Education Observatory Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
)
st.caption("Created by your AI Education Analyst 👩‍🏫")
