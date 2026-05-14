import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA

# Import custom modules
from utils.retriever import get_vector_store
from utils.prompts import PROMPT

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(page_title="BreakoutAI Sales Assistant", page_icon="🤖", layout="centered")
st.title("🤖 BreakoutAI: Sales Assistant Demo")
st.write("Ask me anything about plans, pricing, support, or services.")

# --- 2. API KEY SETUP ---
# Look for the key in environment variables first (Docker), then Streamlit secrets (Local)
api_key = os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")

if api_key:
    os.environ["GROQ_API_KEY"] = api_key
else:
    st.error("❌ GROQ_API_KEY not found! Please provide it as an environment variable or in secrets.toml.")
    st.stop()

# --- 3. SIDEBAR SETTINGS ---
with st.sidebar:
    st.header("⚙️ Settings")
    k_value = st.slider("Number of retrieved chunks", 1, 10, 3)
    show_sources = st.checkbox("Show source documents", value=True)
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# --- 4. LOAD KNOWLEDGE BASE ---
@st.cache_resource
def setup_knowledge_base():
    return get_vector_store()

try:
    with st.spinner("🔄 Loading company knowledge base..."):
        vector_store = setup_knowledge_base()
        llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0, api_key=api_key)
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=vector_store.as_retriever(search_kwargs={"k": k_value}),
            return_source_documents=True,
            chain_type_kwargs={"prompt": PROMPT}
        )
except Exception as e:
    st.error(f"❌ Error initializing application: {e}")
    st.stop()

# --- 5. CHAT INTERFACE ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_question = st.chat_input("Ask your question here...")

if user_question:
    st.session_state.messages.append({"role": "user", "content": user_question})
    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            try:
                response = qa_chain.invoke({"query": user_question})
                answer = response["result"]
                st.markdown(answer)

                if show_sources:
                    with st.expander("📄 View Source Chunks"):
                        for i, doc in enumerate(response["source_documents"], start=1):
                            st.markdown(f"### Source {i}")
                            st.write(doc.page_content)
                            st.divider()

                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"❌ Error generating response: {e}")