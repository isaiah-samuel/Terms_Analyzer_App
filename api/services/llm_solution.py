import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def harmful_clause_analysis():
    """
    Returns a chain that analyzes documents for harmful or risky clauses.
    """

    groq_api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv("GROQ_MODEL", "llama-3.1-70b-versatile")

    if not groq_api_key:
        raise ValueError("❌ GROQ_API_KEY is missing. Add it to your .env file.")

    # Initialize model
    llm = ChatGroq(api_key=groq_api_key, model=model_name)

    # Prompt for analyzing clauses
    prompt = ChatPromptTemplate.from_template("""
You are a legal AI assistant. Analyze the following text for potentially harmful, risky, or unusual clauses.

Text:
{document}

Return your response in this structure:

- **Summary**: Short summary of the contract terms.
- **Potential Risks**: Key harmful clauses listed clearly.
- **Safety Rating**: Rate from 1 (Safe) to 10 (Very risky).
    """)

    return prompt | llm
