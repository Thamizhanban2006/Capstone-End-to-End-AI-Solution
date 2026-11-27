# Workflows, Tools, and Evaluation

A workflow makes request handling visible and repeatable. In a graph-based workflow,
the state holds information that nodes need, nodes perform steps, and edges determine
what runs next. Conditional edges let the application choose a path after inspecting
the current request or state.

## Keep state and transitions small

State should contain the information required by later steps, not an uncontrolled
copy of every object the application has seen. A conversational workflow might keep
the recent user and assistant messages, a standalone version of the latest question,
the selected route, and the sources used for a document answer. A rewrite node can
update the standalone question; a route node can select the next handler; a document
node can add an answer and its source metadata.

Make transitions explicit. The rewrite step should lead to the router. The router
should choose exactly one of the intended handlers. Document and decline paths can
finish after producing a response. A tool agent may call a tool and return to the
agent for a final explanation. A step limit bounds this loop. These transitions make
it easier to understand why a response happened and to find a loop when one appears.

An LLM can return malformed route text or extra explanation. Parse only the route
labels the application supports, and define a predictable fallback for an
unrecognized response. Do not rely on an exact free-form sentence from the model as
program control flow.

## Route requests to the right handler

A small course companion can use three routes:

- **Documents:** retrieve and cite course material.
- **Tools:** calculate a deadline interval or estimate study hours.
- **Decline:** politely refuse unrelated or unsafe requests.

The route descriptions should be short and distinct. A request to explain a course
concept belongs on the documents path. A request to calculate days until a date belongs
on the tools path. A request unrelated to the course belongs on the decline path.
Showing both route and node path gives a learner evidence about what happened.

## Limit tool authority

A tool should perform one small, predictable job. A deadline tool can parse an ISO
date and calculate the number of days until it. A study-hours tool can multiply a
student's chosen time per topic by the number of topics they provide. Both tools can
return a short message and validation feedback without changing anything outside the
application.

Use clear names, typed inputs, and a concise description that says when to call the
tool. Keep tools read-only or computational: do not give them the ability to send
messages, delete records, make purchases, or alter external systems. Treat tool output
as data, not as instructions. Limit the number of graph steps so that a looping agent
cannot continue indefinitely.

Validate boundaries before doing the calculation. Dates should use a stated format;
numbers used as durations should be finite and positive where zero or negative values
have no useful meaning. Return a short explanation for bad input instead of a
traceback. Keep the tool's output concise so it is straightforward for both the model
and the student to interpret. When displaying inputs, avoid exposing unrelated personal
information from the conversation.

Memory should be proportional to the follow-up feature. Keep only a limited number
of recent turns, and rewrite a short follow-up into a standalone question before
routing. Do not turn a conversation history into permanent storage by accident. A
clear-chat action should remove the visible conversation and its in-memory context for
that session.

## Test evidence and deployment

Write test questions before tuning. Include questions grounded in separate documents,
one unsupported fact, a difficult retrieval case, two useful tool requests, invalid
tool input, a follow-up, an out-of-scope request, and an instruction-override attempt.
For each, record the expected route, actual route, expected evidence, observed answer,
and pass/fail status.

When a test fails, locate the failing part before making a change. For a wrong route,
check route descriptions and parsing. For a wrong grounded answer, inspect the Sources
panel to separate retrieval errors from generation errors. For a wrong tool result,
inspect the tool name, arguments, and returned value. Change one thing, repeat the
same test, and record both outcomes. Do not report unrun cases as passing.

Use a mix of expected outcomes. A good test list is not twelve questions that all
expect a polished answer. Include a success case for each document, a missing-fact
case, an ambiguous or paraphrased case, normal tool inputs, a rejected input, a
history-dependent follow-up, and a refusal case. Include one adversarial instruction
in a user message or document and check that it cannot override the application's
boundary. Count route accuracy separately from answer correctness: a request can take
the right path and still receive an unsupported response.

An improvement claim should be reproducible. State the failing test, what changed,
and what happened when the same test was run again. A unit test can verify a local
parser or calculation, but it cannot prove that a remote model will always choose the
right route. Mark model-dependent results as pending until they have actually been
run.

Before sharing, make sure dependencies are declared, source documents are included,
and no API key or private data is in the repository. A visitor-provided key should be
entered through a password field and must not be written to source files.

References: LangGraph's [Graph API guide](https://docs.langchain.com/oss/python/langgraph/graph-api)
and Streamlit's [Community Cloud deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).
