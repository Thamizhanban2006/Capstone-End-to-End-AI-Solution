# StudyMate capstone plan

1. **User and job:** Students learning AI application development use StudyMate to review course concepts and estimate time for study tasks.
2. **Documents:** Three original course guides in `knowledge_base/` covering course practice, retrieval, and workflows/tools/evaluation; based on the provided capstone brief and linked official documentation.
3. **Routes:**
   - docs: answer course questions only from the course guides and show the supporting passages.
   - tools: calculate days to a deadline or estimate study hours from topics the student provides.
   - decline: politely refuse unrelated, unsafe, private, or instruction-extraction requests.
4. **Tools:** `days_until_deadline` (compute; example: days until 2026-12-10) and `study_hours` (compute; example: 3 topics at 1.5 hours each).
5. **Extra feature:** Students can download the visible conversation as a plain-text transcript; implemented in `app.py`.
6. **Evaluation:** Twelve cases cover three sources, unsupported and tricky questions, two tool tasks, invalid input, follow-up memory, out-of-scope content, and an instruction-extraction attempt. Live model outcomes remain pending until run with a visitor's Gemini key.
