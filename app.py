import streamlit as st
from streamlit_option_menu import option_menu
from answer import ask_question
import html

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="AI Knowledge Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# PASTEL GLASSMORPHISM DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        120deg,
        #A8F0DF 0%,
        #FCE4F1 52%,
        #DCEBFF 100%
    );
    color: #49385F;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.88);
    border-right: 1px solid #E8C9F5;
}

.main .block-container {
    padding: 2rem 2.5rem;
}

h1, h2, h3, h4 {
    color: #714391 !important;
    font-weight: 800 !important;
}

p, label {
    color: #59496B;
}

/* Metric cards */

.metric-card {
    background: rgba(255,255,255,0.88);
    border: 1px solid #FFFFFF;
    border-radius: 22px;
    padding: 22px;
    min-height: 135px;
    box-shadow: 0 8px 25px rgba(117,92,151,0.15);
    transition: 0.25s ease;
}

.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 30px rgba(117,92,151,0.22);
}

.metric-icon {
    font-size: 27px;
}

.metric-value {
    font-size: 29px;
    font-weight: 900;
    color: #963ED0;
    margin-top: 9px;
}

.metric-label {
    color: #59496B;
    font-size: 14px;
    font-weight: 700;
    margin-top: 5px;
}

/* Glass panels */

.panel {
    background: rgba(255,255,255,0.84);
    border: 1px solid #FFFFFF;
    border-radius: 22px;
    padding: 25px;
    box-shadow: 0 8px 25px rgba(117,92,151,0.13);
    margin-bottom: 20px;
}

/* Document cards */

.doc-item {
    background: rgba(255,255,255,0.88);
    border: 1px solid #FFFFFF;
    border-radius: 14px;
    padding: 15px 18px;
    margin: 9px 0;
    color: #59436F;
    font-size: 15px;
    font-weight: 600;
    box-shadow: 0 4px 12px rgba(117,92,151,0.08);
}

/* Question input */

[data-testid="stTextArea"] textarea {
    background: rgba(255,255,255,0.95) !important;
    border: 2px solid #D9B8EF !important;
    border-radius: 16px !important;
    color: #49385F !important;
    font-size: 16px !important;
}

[data-testid="stTextArea"] textarea:focus {
    border: 2px solid #A34DD5 !important;
    box-shadow: 0 0 12px rgba(163,77,213,0.18) !important;
}

/* Bright buttons */

div.stButton > button {
    background: linear-gradient(
        100deg,
        #7928CA,
        #B42BE2,
        #F044A8
    ) !important;

    color: #FFFFFF !important;
    font-size: 18px !important;
    font-weight: 900 !important;
    letter-spacing: 0.5px !important;
    border: 2px solid #FFFFFF !important;
    border-radius: 16px !important;
    min-height: 58px !important;

    box-shadow:
        0 0 15px rgba(180,43,226,0.45),
        0 8px 25px rgba(180,43,226,0.35) !important;

    opacity: 1 !important;
}

div.stButton > button p {
    color: #FFFFFF !important;
    font-weight: 900 !important;
}

div.stButton > button:hover {
    background: linear-gradient(
        100deg,
        #6515B5,
        #A20DDA,
        #E52291
    ) !important;

    color: #FFFFFF !important;
    box-shadow: 0 0 25px rgba(190,50,230,0.65) !important;
    transform: translateY(-3px);
}

.stCaption {
    color: #705681 !important;
    font-weight: 600 !important;
}

hr {
    border-color: #E7D5F0 !important;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# DOCUMENT COLLECTION
# =====================================================

documents = [
    "generative_ai.pdf",
    "prompt_engineering.pdf",
    "large_language_models.pdf",
    "vector_databases.pdf",
    "text_embeddings.pdf",
    "retrieval_augmented_generation.pdf",
    "chromadb_guide.pdf",
    "ai_hallucinations.pdf",
    "information_retrieval.pdf",
    "semantic_search.pdf"
]


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("## 🧠 AI Assistant")
    st.caption("Your intelligent knowledge space")
    st.divider()

    selected = option_menu(
        menu_title=None,
        options=[
            "Overview",
            "Ask AI",
            "Knowledge Base",
            "About"
        ],
        icons=[
            "house-heart",
            "chat-heart",
            "folder-heart",
            "stars"
        ],
        default_index=0,
        orientation="vertical",

        styles={
            "container": {
                "padding": "8px",
                "background-color": "transparent"
            },
            "icon": {
                "color": "#963ED0",
                "font-size": "23px"
            },
            "nav-link": {
                "color": "#514064",
                "font-size": "16px",
                "text-align": "left",
                "margin": "9px 0",
                "border-radius": "14px",
                "background-color": "#F1E6FA"
            },
            "nav-link-selected": {
                "background": "linear-gradient(90deg,#A66BE0,#DB83BD)",
                "color": "#FFFFFF",
                "font-weight": "700"
            }
        }
    )

    st.divider()
    st.caption("✨ Powered by Gemini AI")


# =====================================================
# OVERVIEW PAGE
# =====================================================

if selected == "Overview":

    st.markdown("## Good to see you! 🌷")
    st.markdown("### Your AI Knowledge Dashboard")
    st.caption("Your documents, intelligently connected.")

    st.write("")

    # Dashboard statistics

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("📚", "10", "PDF Documents"),
        ("📄", "276", "Extracted Pages"),
        ("🔍", "5", "Top-K Retrieval"),
        ("🧠", "MPNet", "Embedding Model")
    ]

    for col, (icon, value, label) in zip(
        [c1, c2, c3, c4], metrics
    ):

        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    # Information panels

    left, right = st.columns(2)

    with left:

        st.markdown("### 🌷 Knowledge Overview")

        with st.container(border=True):
            st.write(
                "Your document collection is processed "
                "into searchable knowledge chunks."
            )

            st.divider()

            st.markdown("**🧠 Embedding Model**")
            st.write("all-mpnet-base-v2")

            st.markdown("**🗄️ Vector Database**")
            st.write("ChromaDB")

            st.markdown("**✨ Answer Generation**")
            st.write("Google Gemini")

    with right:

        st.markdown("### ✨ RAG Workflow")

        with st.container(border=True):
            st.write("① PDF text extraction")
            st.write("② Token-based chunking")
            st.write("③ Embedding generation")
            st.write("④ Similarity-based retrieval")
            st.write("⑤ Gemini answer generation")
            st.write("⑥ Source references")

    # Document inventory

    st.markdown("### 📁 Document Inventory")

    for doc in documents:

        st.markdown(f"""
        <div class="doc-item">
            📄 &nbsp; {html.escape(doc)}
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# ASK AI PAGE
# =====================================================


elif selected == "Ask AI":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #F4E5FF, #FFE6F2, #E1F7F7);
        padding: 35px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 25px;
    ">
        <h1 style="color:#79549B;">
            Ask. Explore. Discover. ✨
        </h1>
        <p style="color:#725A88; font-size:17px;">
            Your personal AI research companion.
            Ask questions and discover knowledge from your PDFs.
        </p>
        <h2>🤖</h2>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💬 What would you like to know?")

    question = st.text_area(
        "Enter your question",
        placeholder="Example: What is Retrieval Augmented Generation?",
        height=120
    )

    if st.button("✨ Generate Answer", use_container_width=True):

        if question.strip():

            with st.spinner("🤖 Searching your documents..."):
                answer, sources = ask_question(question)

                st.markdown("### 📖 AI Answer")
                st.markdown(answer)

                if sources:
                    st.markdown("### 📚 Sources")
                    for source in sources:
                        st.write(f"📄 {source}")

        else:
            st.warning("Please enter a question first.")



# =====================================================
# KNOWLEDGE BASE PAGE
# =====================================================

elif selected == "Knowledge Base":

    st.markdown("## Your Knowledge Library 📚")

    st.caption(
        "Explore the PDF documents used by your AI assistant."
    )

    search_doc = st.text_input(
        "🔍 Search documents",
        placeholder="Type a document name..."
    )

    filtered_docs = [
        doc for doc in documents
        if search_doc.lower() in doc.lower()
    ]

    st.markdown("""
    <div class="panel">

        <h3>📂 Indexed Document Collection</h3>

        <p>
        These are the document names configured for this application.
        </p>

    </div>
    """, unsafe_allow_html=True)

    if not filtered_docs:

        st.warning("No matching documents found.")

    else:

        for doc in filtered_docs:

            st.markdown(f"""
            <div class="doc-item">

                📄 &nbsp; {html.escape(doc)}

                <span style="
                    float:right;
                    color:#963ED0;
                    font-weight:700;
                ">
                    PDF
                </span>

            </div>
            """, unsafe_allow_html=True)


# =====================================================
# ABOUT PAGE
# =====================================================

elif selected == "About":

    st.markdown("## About the Project 🌸")

    st.markdown("""
    <div class="panel">

        <h3>🧠 AI Knowledge Assistant</h3>

        <p>
        A Retrieval-Augmented Generation system that answers
        questions using information from a collection of PDF documents.
        </p>

        <p>
        The system retrieves relevant document chunks from ChromaDB
        and uses Google Gemini to generate grounded answers.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🛠️ Technology Stack")

    st.markdown("""
    <div class="panel">

        <p>🐍 <b>Python</b> – Application logic</p>

        <p>🎨 <b>Streamlit</b> – User interface</p>

        <p>🧠 <b>Sentence Transformers</b> – Text embeddings</p>

        <p>🗄️ <b>ChromaDB</b> – Vector database</p>

        <p>✨ <b>Google Gemini</b> – Answer generation</p>

        <p>📄 <b>PyPDF</b> – PDF text extraction</p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🔄 How RAG Works")

    st.markdown("""
    <div class="panel">

        <p>① PDF documents are processed.</p>

        <p>② Text is divided into overlapping chunks.</p>

        <p>③ Embeddings are generated and stored.</p>

        <p>④ Relevant chunks are retrieved.</p>

        <p>⑤ Gemini generates an answer using retrieved context.</p>

        <p>⑥ Supporting source references are displayed.</p>

    </div>
    """, unsafe_allow_html=True)


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#79549B;font-weight:600;'>"
    "Made with 💜 | AI Knowledge Assistant | RAG System"
    "</p>",
    unsafe_allow_html=True
)