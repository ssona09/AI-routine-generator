# app.py
from langchain_community.llms import Ollama
from langchain_community.vectorstores import Chroma
from langchain.prompts import PromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain_community.embeddings import OllamaEmbeddings

PERSIST_DIR = "chroma_db"

SYSTEM_PROMPT = """You are a thoughtful coach that designs realistic, step-by-step routines.
Use the provided context to create a concise plan.
Respond with two sections if applicable:
- 🌅 Morning (or Start)
- 🌙 Evening (or End)
Constrain to 5-8 bullets per section. Be specific and actionable."""

TEMPLATE = """{system}

Context:
{context}

User goal:
{question}

Now produce the routine:
"""

def main():
    llm = Ollama(model="llama3")  # ensure `ollama pull llama3` and `ollama serve`
    embeddings = OllamaEmbeddings(model="llama3")
    vectordb = Chroma(persist_directory=PERSIST_DIR, embedding_function=embeddings)
    retriever = vectordb.as_retriever(search_kwargs={"k": 4})

    prompt = PromptTemplate.from_template(TEMPLATE)

    # RAG pipeline: retrieve -> format prompt -> call LLM
    def format_docs(docs):
        return "\n\n".join(d.page_content for d in docs)

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough(), "system": RunnablePassthrough()}
        | prompt
        | llm
    )

    print("✨ Ask for any routine (type 'exit' to quit).")
    while True:
        q = input("\nYour request: ").strip()
        if q.lower() in {"exit", "quit"}:
            break
        out = chain.invoke({"system": SYSTEM_PROMPT, "question": q})
        print("\n" + str(out).strip() + "\n")

if __name__ == "__main__":
    main()
