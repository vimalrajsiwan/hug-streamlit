from langchain_community.tools import ArxivQueryRun, WikipediaQueryRun
from langchain_community.utilities import ArxivAPIWrapper, WikipediaAPIWrapper
from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.tools.retriever import create_retriever_tool
from langchain import hub
from langchain.agents import create_openai_tools_agent, AgentExecutor
from dotenv import load_dotenv
import os

load_dotenv()


api_wiki_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max= 250)
wiki_tools = WikipediaQueryRun(api_wrapper=api_wiki_wrapper)
print("wiki_tools: ", wiki_tools.name)

api_arxiv_wrapper = ArxivAPIWrapper(top_k_results= 1, doc_content_chars_max=250)
arxiv_tools = ArxivQueryRun(api_wrapper= api_arxiv_wrapper)
print("arxiv_tools: ", arxiv_tools.name)

tools = [wiki_tools, arxiv_tools]
# print(tools)

loader = WebBaseLoader("http://vizlyx.com/", header_template={
        "User-Agent": "Mozilla/5.0"
    })
docs = loader.load()

documents = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200).split_documents(docs)
venctordb = FAISS.from_documents(documents=documents, embedding= OpenAIEmbeddings())

retriver = venctordb.as_retriever()

retriver_tool = create_retriever_tool(retriever= retriver, name="vizlyx-search", description="get info related to vizlyx company")

print(retriver_tool.name)


llm = ChatOpenAI()


tools = [wiki_tools, arxiv_tools, retriver_tool]
print(tools)

prompt = hub.pull("hwchase17/openai-functions-agent")

print("----------------------------------------------")
print(prompt.messages)

agent = create_openai_tools_agent(llm=llm, tools= tools, prompt= prompt)

print(agent)

agent_executor = AgentExecutor(agent= agent, tools= tools, verbose= True )

print("-------------------------------------")
print(agent_executor)

response = agent_executor.invoke({"input": "what is tesla"})
print(response)