# import streamlit as st
# from langchain_community.tools import ArxivQueryRun, WikipediaQueryRun, DuckDuckGoSearchRun
# from langchain_community.utilities import ArxivAPIWrapper, WikipediaAPIWrapper, DuckDuckGoSearchAPIWrapper
# from langchain_community.document_loaders import WebBaseLoader
# from langchain_openai import ChatOpenAI, OpenAIEmbeddings
# from langchain_community.vectorstores import FAISS
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain.tools.retriever import create_retriever_tool
# from langchain import hub
# from langchain.agents import create_openai_tools_agent, AgentExecutor, initialize_agent, AgentType
# from langchain.callbacks import StreamlitCallbackHandler
# from dotenv import load_dotenv
# import os

# load_dotenv()

# # arxiv   -- for research data search
# arxiv_wrapper = ArxivAPIWrapper(top_k_results= 1, doc_content_chars_max= 250)
# arxiv = ArxivQueryRun(api_wrapper= arxiv_wrapper)

# # wiki 
# wiki_wrapper = WikipediaAPIWrapper(top_k_results= 1, doc_content_chars_max= 250)
# wiki = WikipediaQueryRun(api_wrapper= wiki_wrapper)

# # duck duck -- to search on internet   [it is similar to google search  -- ]
# search = DuckDuckGoSearchRun(name= "Search")


# st.title("Chat Search with Langchain")
# st.sidebar.title("Settings")

# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         {"role": "assistant", "content": "Hi, I am chatbot, who can search on the web. How can I help you?"}
#     ]

# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).write(msg["content"])


# if prompt := st.chat_input("Ask any question"):
#     st.session_state.messages.append(
#         {"role": "user", "content": prompt}
#     )

#     st.chat_message("user").write(prompt)

#     llm = ChatOpenAI(streaming= True)

#     tools = [search, arxiv, wiki]

#     search_agent = initialize_agent(tools= tools, llm= llm, 
#                                     agent= AgentType.ZERO_SHOT_REACT_DESCRIPTION,
#                                     handling_parsing_errors = True)


#     with st.chat_message("assistant"):
#         st_cb = StreamlitCallbackHandler(st.container(), expand_new_thoughts= False)
#         response = search_agent.run(st.session_state.messages, callbacks= [st_cb])
#         st.session_state.messages.append({
#             "role": "assistant", "content": response
#         })

#         st.write(response)

import streamlit as st

st.header("This is my sample app!")
st.subheader("I am deploying on Hugging Face Spaces.")
st.write("Thank you for your patience.")