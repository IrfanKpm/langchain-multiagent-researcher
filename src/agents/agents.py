from langchain.agents import create_agent
from langchain_core.output_parsers import StrOutputParser

from src.tools.tools import search_tool,scrape_tool

from src.config.models import get_llm
from src.config.settings import RESEARCH_MODEL,READER_MODEL,WRITER_MODEL,CRITIC_MODEL
from src.config.prompts import WRITER_PROMPT,CRITIC_PROMPT


# Agent1 : SearchAgent
def build_search_agent():
    return create_agent(
        model=get_llm(RESEARCH_MODEL),
        tools=[search_tool]
    )

# Agent2 : ReaderAgent
def build_reader_agent():
    return create_agent(
       model=get_llm(READER_MODEL),
       tools=[scrape_tool]
    )

writer_chain = WRITER_PROMPT | get_llm(WRITER_MODEL) | StrOutputParser()
critic_chain = CRITIC_PROMPT | get_llm(CRITIC_MODEL) | StrOutputParser()