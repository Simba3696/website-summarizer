import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from scraper import fetch_website_contents

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY is not set in .env")

groq_api_base_url = os.getenv("GROQ_API_BASE_URL", "https://api.groq.com/openai/v1")

os.environ["OPENAI_API_KEY"] = groq_api_key
os.environ["OPENAI_BASE_URL"] = groq_api_base_url

prompt = ChatPromptTemplate.from_template(
    "Give a short, friendly summary of this website:\n\n{website}"
    )

model = ChatOpenAI(model="llama-3.3-70b-versatile", temperature=0.3)

parser = StrOutputParser()

chain = prompt | model | parser

def summarize_website(url):
    return chain.invoke({"website": fetch_website_contents(url)})


print(summarize_website("https://www.anthropic.com"))