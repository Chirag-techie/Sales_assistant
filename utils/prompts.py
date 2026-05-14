from langchain.prompts import PromptTemplate

prompt_template = """
You are a helpful AI sales assistant.

Use ONLY the provided context to answer the question.

If the answer is not present in the context, say:
"I could not find that information in the company documents."

Keep answers:
- professional
- concise
- accurate

Context:
{context}

Question:
{question}

Answer:
"""

PROMPT = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)