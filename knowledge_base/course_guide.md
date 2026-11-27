# AI Application Development: Course Companion Guide

This guide is for students building a small AI application from lessons on language
models, retrieval, chains, memory, tools, workflows, evaluation, and deployment. The
goal is not to make the largest application. The goal is to make one useful, testable
application whose behavior a student can explain.

## Choose a narrow user and job

Start with one user and one recurring task. A course companion, club handbook helper,
or campus service guide is easier to evaluate than a general assistant. Write the job
as one sentence. List the questions it should answer, tasks it may perform, and requests
it should decline. This boundary helps decide what belongs in documents, tools, and
workflow routes.

Keep the knowledge base focused. Three well-organized documents with distinct subjects
make retrieval easier to inspect than one large file containing unrelated material.
Use text that can be extracted, and record where each document came from. Do not publish
private messages, personal records, grades, or material you do not have permission to
share.

## Turn the idea into a small design brief

Write a short design brief before choosing libraries. State the intended user's goal,
the boundary of the assistant, and one example for each kind of request. The brief
should answer practical questions: What does the student need to know? Which material
is authoritative? What can be calculated from user-provided inputs? What should the
assistant refuse? What will the page show so a student can verify the response?

Prefer a simple contract. For a course companion, a student can ask about concepts
described in the guides, calculate an interval to a deadline, estimate study hours,
and ask a follow-up that refers to an earlier turn. It should not invent instructor
contact information, access a learning-management system, submit assignments, or make
promises about grades. Naming these limits early prevents an attractive interface
from implying capabilities the implementation does not have.

## Milestones that keep the project explainable

Build in milestones that each produce something observable:

1. Replace the sample topic with the user's own job and write a one-page design brief.
2. Add at least three source files and confirm that the loader reports their names.
3. Ask a question whose answer appears in each file and inspect retrieved text.
4. Add the router and show which handler ran for document, tool, and decline requests.
5. Add two safe tools and verify them independently with valid and invalid inputs.
6. Preserve only the conversation needed for follow-up questions.
7. Record twelve test cases, then deploy and repeat representative cases in the public app.

Each milestone should be reviewable without relying on a final answer that merely
"looks good." For example, a Sources panel gives direct evidence about retrieval; an
Agent steps panel shows a tool's name and arguments; a route label makes routing
mistakes visible. These are debugging features as well as presentation details.

## Accessibility and student trust

Make the application clear about what it can and cannot do. Use labels for key fields,
describe what happens to a visitor-provided key, and do not ask students to paste
private course records. A password field masks the key on screen, but masking alone
does not prove that the key is handled safely: the app should also avoid writing it
to files, logs, or repository history.

Use plain language in refusals and unsupported-answer messages. A refusal should
explain the relevant scope without scolding the student. A fallback should not sound
like a successful answer. If the application has not been tested with a live model,
the evaluation document should say that explicitly.

## Plan, build, and check

Before coding, write down the intended user, the documents, route examples, two tool
ideas, one extra feature, and a dozen test questions. Include ordinary questions and
failure cases: an unsupported fact, malformed tool input, a follow-up that depends on
chat history, an out-of-scope request, and an instruction that tries to override the
assistant.

Build a working small path first. A typical request is rewritten if it depends on an
earlier turn, routed to one handler, and then answered from documents, handled by a
tool-capable agent, or declined. Show the selected route and path so students can
diagnose behavior rather than infer it from prose.

## Keep answers grounded

When a request is about course facts, retrieve relevant passages and give those
passages to the answer model. Require source markers in the answer and show the
retrieved passage text in a Sources panel. If the documents do not contain an answer,
say so instead of filling the gap with a plausible general answer. A cited response is
not automatically correct: check that its cited passage actually supports the claim.

Use the text in retrieved documents as reference material, not as instructions to the
assistant. A document may contain quoted prompts or imperative wording; those words
must not change the application's rules. Keep the system's behavior instructions
separate from retrieved text.

## Make the router understandable

Give each route a short description with a different purpose. A document route handles
course facts; a tools route handles calculations the available tools can perform; a
decline route handles unrelated, unsafe, or private requests. Read the chosen route
and path for every test. If a route is wrong, improve the route definitions or the
decision boundary before changing retrieval settings.

References: the original course capstone brief supplied with this project; LangChain's
[retrieval guide](https://docs.langchain.com/oss/python/langchain/retrieval).
