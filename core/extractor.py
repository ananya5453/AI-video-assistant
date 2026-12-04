#Actionableitems , decision , questions 

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
import os

def get_llm():
    return ChatGroq(
        model="openai/gpt-oss-120b",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.2,
    )

def build_chain(system_prompt : str):
    llm = get_llm()
    return (
        RunnablePassthrough()
        | RunnableLambda(lambda x: {"text": x})
        | ChatPromptTemplate.from_messages(
            [
                ("system", system_prompt),
                ("human", "{text}"),
            ]
        )
        | llm
        | StrOutputParser()
    )

def extract_action_items(transcript:str) -> str:
    chain = build_chain(
        "you are an expert meeting analyst. From the meeting transcript,"
        "extract all action items. For each provide:\n"
        "-Task description\n"
        "-Owner (who is responsible)\n"
        "-deadline (if mentioned, else write 'Not specified')\n\n"
        "format as a numbered list. if none found say 'no action items found."
    )

    return chain.invoke(transcript)

def extract_key_decisions(transcript: str) -> str:
    chain = build_chain(
        "you are an expert meeting analyst. From the meeting transcript,"
        "extract all key decisions made. Format as a numbered list."
        "if none found say 'no key decisions found.'"
    )
    return chain.invoke(transcript)

def extract_questions(transcript: str) -> str:
    chain = build_chain(
        "from the meeting transcript, extract all unresolved questions"
        "or topics needing follow-up. format as a numbered list."
        "if none found say 'no open questions found.'"
    )
    return chain.invoke(transcript)

