import os
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI

# Connect to database
db = SQLDatabase.from_uri(f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@postgres:{os.getenv('POSTGRES_PORT')}/{os.getenv('POSTGRES_DB')}")

# Create LLM
llm = ChatOpenAI(model="gpt-4", openai_api_key=os.getenv("OPENAI_API_KEY"), temperature=0)

# Create agent
agent = create_sql_agent(llm=llm, db=db, agent_type="openai-tools", verbose=True)

# Run a sample query
result = agent.invoke({"input": "How many container moves are in the database?"})
print(result["output"])
