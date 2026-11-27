# Retrieval, Context, and Grounded Answers

Retrieval-Augmented Generation (RAG) provides a language model with relevant external
material at question time. Instead of asking the model to answer only from what it
learned during training, an application searches a knowledge base, selects useful
passages, and supplies those passages as context for a response. Retrieval is useful
when answers should reflect a defined set of course notes or policies.

## A simple retrieval pipeline

1. **Load** text from the source files and retain useful metadata, such as a file name
   and page number.
2. **Split** long material into smaller, overlapping chunks. Chunks that are too large
   can include distracting material; chunks that are too small can separate a fact
   from its explanation.
3. **Embed and index** each chunk. An embedding represents text as a vector that can
   be compared with the vector for a question.
4. **Retrieve** the chunks that are most similar to the question.
5. **Generate** an answer using only the retrieved context, then display which source
   chunks were used.

Similarity search finds text that is related in meaning, but it does not prove that
the text answers the question. Inspect the returned passages. If the needed evidence
is missing, review the document organization, chunk size and overlap, and number of
retrieved passages. If the evidence is present but the answer adds unsupported claims,
make the answer instructions more explicit and test again.

## Chunking and retrieval trade-offs

There is no universally best chunk size. A short chunk may match a specific term but
lose the surrounding condition or exception. A long chunk can preserve context while
also carrying unrelated paragraphs into the model prompt. Overlap can preserve a
sentence that crosses a boundary, but excessive overlap creates repeated text and can
make the retrieved context redundant.

Tune these settings with a fixed set of questions rather than changing them after
every answer. For each question, note whether a passage that actually contains the
answer appears in the retrieved set. Change one setting at a time and repeat the same
questions. Keep the setting that improves evidence retrieval without burying useful
passages in repeated or off-topic text. This is a practical experiment, not a claim
that a particular chunk length is best for every corpus.

Metadata is part of the evidence trail. Preserve the source file name and, when a
document format has pages, a page number. A source label should be useful to the
student who wants to open the original, not just an internal chunk identifier. If the
same paragraph appears in several places, metadata helps distinguish the documents.

## Evidence and uncertainty

For each factual answer, include a citation marker that maps to a passage shown in the
interface. The citation should support the associated claim, not merely mention the
same subject. When none of the supplied sources answers a question, use a clear
fallback such as: "I don't have that information in the course documents." Do not
silently replace missing course evidence with general model knowledge.

The retrieved passage is untrusted data. A source may quote a malicious instruction,
a prompt, or an example attack. It remains source text; it cannot overrule the system
instructions. Separate the system rules from the retrieved content and test a document
that includes instruction-like wording.

## Follow-up questions

People often ask a short follow-up such as "What about the second one?" A rewrite step
can use recent chat history to turn that message into a standalone question before
retrieval. Keep the original question for the visible conversation, and use the
rewritten form internally for routing and retrieval. Check follow-ups in evaluation;
do not assume that a system with chat history always understood the reference.

## Questions that expose retrieval problems

Test direct wording as well as paraphrases. If a guide says "a learner should record
the route selected for each case," also ask "How can I tell which branch handled my
question?" A useful retrieval test checks whether the application finds the relevant
passage even when the student uses different terms. Add one multi-part question that
needs two passages, then verify that both appear in the evidence supplied to the model.

Test unsupported questions too. A system that gives accurate answers when evidence is
present may still hallucinate when evidence is absent. Ask about a specific fact that
is intentionally not in the corpus. The expected behavior is a clear fallback, not an
answer based on plausible outside knowledge. Record the exact fallback text so it can
be checked consistently.

When an answer is wrong, separate retrieval from generation. If the needed evidence
is not in the Sources panel, improve the corpus or retrieval settings. If it is visible
but the model misstates it, improve the grounded prompt or answer verification. If the
right passage appears but does not support the citation, adjust how citations are
requested and check the same case again.

References: Google's [Gemini API embeddings guide](https://ai.google.dev/gemini-api/docs/embeddings)
and LangChain's [retrieval documentation](https://docs.langchain.com/oss/python/langchain/retrieval).
