# PART C: PROMPT ENGINEERING & GENERATION

## 1. Prompt Design

Initial Prompt:
- Basic context + question
- No control over hallucination

Improved Prompt:
- Added instruction to only use provided context
- Prevents the model from generating unsupported answers

---

## 2. Context Window Management

Top-k retrieval was used to limit the number of chunks passed to the model.

This ensures:
- Only relevant data is included
- Reduces noise in the prompt

---

## 3. Experiments

### Query:
"What is Ghana's total budget?"

#### Prompt 1 (Basic):
- Result: Model guessed or gave incomplete answer

#### Prompt 2 (Improved):
- Result: Model correctly stated that information was not found

---

## 4. Analysis

The improved prompt reduced hallucination and ensured more reliable answers.

---

## Conclusion

Prompt engineering significantly improved response accuracy and reliability.