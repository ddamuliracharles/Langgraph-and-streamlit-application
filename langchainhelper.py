from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7
)
title_prompt = ChatPromptTemplate.from_template(
    "Generate a creative title for a story about {topic}"
)

story_prompt = ChatPromptTemplate.from_template(
"Write a short story titled '{title}'. The story must clearly reflect a {mood} tone. Make the emotions, language, and events strongly {mood}.")

chain = (
    title_prompt
    | llm
    | StrOutputParser()
    | (lambda title, **kwargs: {
        "title": title,
        "mood": kwargs.get("mood")
    })
    | story_prompt
    | llm
    | StrOutputParser()
)