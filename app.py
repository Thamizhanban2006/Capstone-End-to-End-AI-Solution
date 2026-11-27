import hashlib
import streamlit as st

import graph_core
import rag_core

st.set_page_config(page_title="StudyMate", page_icon="📚")
st.title("📚 StudyMate")
st.caption(
    "A course companion for AI application development. Answers are grounded in "
    "course notes, study tools calculate locally, and your Gemini key stays in this session."
)

api_key = st.sidebar.text_input(
    "Your Gemini API key",
    type="password",
    help="Your key is used for this session and is not written to project files.",
)

if st.sidebar.button("Clear chat"):
    st.session_state.pop("chat", None)
    st.session_state.pop("history", None)

if not api_key:
    st.info("Paste your Gemini API key in the sidebar to start.")
    st.stop()

documents = rag_core.load_folder()
if not documents:
    st.error("No readable documents were found in knowledge_base/.")
    st.stop()

key_fingerprint = hashlib.sha256(api_key.encode("utf-8")).hexdigest()
if st.session_state.get("key_fingerprint") != key_fingerprint:
    try:
        with st.spinner("Reading and indexing the course documents..."):
            store, chunk_count = rag_core.build_store(documents, api_key)
            graph = graph_core.build_graph(graph_core.make_llm(api_key), store)
    except Exception as error:
        st.error(
            f"Could not index the course documents ({type(error).__name__}). "
            "Check your Gemini key, network connection, and available API quota."
        )
        st.stop()
    st.session_state.update(
        key_fingerprint=key_fingerprint,
        chunk_count=chunk_count,
        graph=graph,
        chat=[],
        history=[],
    )

if "chat" not in st.session_state:
    st.session_state.chat = []
    st.session_state.history = []

st.sidebar.write(
    f"Knowledge base: {len(documents)} source file(s), "
    f"{st.session_state.chunk_count} searchable chunk(s)"
)
transcript = "\n\n".join(
    f"{item['role'].title()}: {item['text']}" for item in st.session_state.chat
)
if transcript:
    st.sidebar.download_button(
        "Download chat",
        data=transcript,
        file_name="studymate-chat.txt",
        mime="text/plain",
    )

for item in st.session_state.chat:
    with st.chat_message(item["role"]):
        st.write(item["text"])
        info = item.get("info")
        if info:
            st.caption(
                f"Route: {info['route']} | Path: {' → '.join(info['path'])}"
            )
            if info["sources"]:
                with st.expander("Sources"):
                    for source in info["sources"]:
                        st.markdown(
                            f"**{source['source']}, page {source['page']}**"
                        )
                        st.caption(source["text"][:300])
            if info["steps"]:
                with st.expander(f"Agent steps ({len(info['steps'])})"):
                    for number, step in enumerate(info["steps"], start=1):
                        st.markdown(
                            f"**{number}. {step['tool']}** with `{step['args']}`"
                        )
                        st.caption(f"Result: {step['result'][:300]}")
            if info["stopped"]:
                st.warning("The step limit stopped this run.")

question = st.chat_input("Ask about the course or plan your study time")
if question:
    st.session_state.chat.append({"role": "user", "text": question})
    try:
        answer, info, history = graph_core.run_turn(
            st.session_state.graph,
            st.session_state.history,
            question,
        )
        st.session_state.history = history
    except Exception as error:
        answer = (
            f"That request failed ({type(error).__name__}). "
            "Please check your key or try again."
        )
        info = None
    st.session_state.chat.append(
        {"role": "assistant", "text": answer, "info": info}
    )
    st.rerun()
