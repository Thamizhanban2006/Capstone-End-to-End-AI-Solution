# StudyMate

StudyMate is a LangGraph course companion for students learning AI application
development. It answers from three course guides with source passages, routes study
calculations to two local tools, declines unrelated requests, and keeps recent chat
history for follow-up questions.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Paste your own Gemini API key in the password field. The key is used to create an
in-memory vector index and model client for that session. It is not included in the
source, saved in a project file, or committed. The **Download chat** button exports
the visible conversation as a text file.

## Architecture

```text
Student question
      |
rewrite (uses recent messages for follow-ups)
      |
route (docs | tools | decline)
      |             |              |
   retrieve      agent loop     fixed refusal
   + grounded    + two tools
   answer
```

- `rag_core.py` reads `knowledge_base/`, splits and embeds passages, retrieves source
  chunks, and builds the grounded-answer messages.
- `graph_core.py` defines the graph state, rewrite chain, router, document answer,
  tool agent, decline handler, and visible route/path trace. The graph step limit is 16.
- `tools.py` contains `days_until_deadline` and `study_hours`; both validate input and
  only calculate.
- `app.py` provides the Streamlit chat, visitor key field, Sources/Agent steps panels,
  and transcript download.

## Knowledge-base sources

The three guides are original summaries written for this project. They combine the
user-provided course capstone brief with the following public technical references:

| File | Subject | References |
|---|---|---|
| `knowledge_base/course_guide.md` | Project scope, planning, grounded answers, routing | Course capstone brief supplied by the project owner; [LangChain retrieval guide](https://docs.langchain.com/oss/python/langchain/retrieval) |
| `knowledge_base/retrieval_and_grounding.md` | RAG pipeline, citations, fallback, follow-ups | [Gemini embeddings guide](https://ai.google.dev/gemini-api/docs/embeddings); [LangChain retrieval docs](https://docs.langchain.com/oss/python/langchain/retrieval) |
| `knowledge_base/workflows_tools_and_evaluation.md` | Graph workflows, safe tools, evaluation, deployment | [LangGraph Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api); [Streamlit Community Cloud guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) |

## Limits

- Course answers are limited to retrieved passages. Retrieval can miss relevant
  material, and a citation still needs to be checked against its passage.
- The app does not verify course deadlines or provide general academic advice.
- Deadline and study-hour tools calculate only from inputs the student provides; they
  do not access a calendar or modify external systems.
- The instruction-extraction guard handles common phrases, not every possible unsafe
  request. The model route and grounded prompt are not a substitute for a full safety
  review.
- A live Gemini key and network access are required. No live model evaluation has been
  performed yet; see [eval.md](./eval.md).

## Evaluation and deployment

The planned 12-case evaluation is in [eval.md](./eval.md). Unit tests can be run with:

```powershell
python -m unittest discover -s tests -v
```

For a public deployment, push this folder to a public GitHub repository and select
`app.py` as the entry point in Streamlit Community Cloud. Test the public app in a
private browser window with your own key before sharing it.

## Four questions for the builder

**Why does StudyMate retrieve passages before answering course questions?**  
The answer should be based on the course materials that the student can inspect, not
just on a model's general knowledge. Retrieving first also lets the app show which
passages were used.

**Why are the deadline and study-hour calculations tools?**  
They are small deterministic calculations with clear inputs and outputs. A tool can
compute them consistently and show its arguments and result in the Agent steps panel.

**What does a follow-up rewrite do?**  
It uses recent chat history to make a short follow-up into a standalone question
before routing and retrieval. The original turn remains in the visible chat.

**What is an important limitation?**  
Similarity search can return related text that does not answer the question. Students
must inspect the cited source and record incorrect or unsupported answers in the
evaluation rather than assuming a citation guarantees correctness.
