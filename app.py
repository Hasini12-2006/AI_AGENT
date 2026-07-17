# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from langchain_core.prompts import ChatPromptTemplate

# # Load environment variables
# load_dotenv()
# api_key = os.getenv("OPENAI_API_KEY")

# # Initialize the model
# llm = ChatOpenAI(openai_api_key=api_key, model="gpt-4o-mini")

# # Define a prompt template
# prompt = ChatPromptTemplate.from_template("Translate the following English text to French: {text}")

# # New style: pipe prompt into model
# chain = prompt | llm

# # Run the chain
# result = chain.invoke({"text": "Hello, how are you?"})
# print(result.content)


# from transformers import pipeline

# # Load a small free model
# generator = pipeline("text-generation", model="gpt2")

# # Run it
# result = generator("Translate 'Hello, how are you?' to French.", max_length=50)
# print(result[0]["generated_text"])


import os
from dotenv import load_dotenv
from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()
model_name = os.getenv("HF_MODEL", "Helsinki-NLP/opus-mt-en-fr")

# Build Hugging Face translation pipeline (generic task name)
translator = pipeline("translation", model=model_name)

# Wrap in LangChain
llm = HuggingFacePipeline(pipeline=translator)

# Prompt template
prompt = ChatPromptTemplate.from_template("Translate to French: {text}")

# Chain
chain = prompt | llm

# Run
result = chain.invoke({"text": "Hello, how are you?"})
print(result)



