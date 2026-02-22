import os
from dotenv import load_dotenv
from openai import OpenAI
from requests import Request, Session, Response
from pypdf import PdfReader

load_dotenv(override=True)
groq = OpenAI(api_key=os.getenv('GROQ_API_KEY'), base_url="https://api.groq.com/openai/v1")
reader=PdfReader("C:/Users/MSI/Downloads/sample.pdf")
text=""
for pages in reader.pages:
    text=text+pages.extract_text()
def chat_with_groq(text):
    usertext="hi"
    while usertext!="exit":
        usertext=input("What is your question about the following text? ")
        system_prompt="You are a helpful assistant that answers questions about the given text. :"+text  
        system_prompt=system_prompt+"\nAnswer the question in a concise and informative manner. If the question cannot be answered based on the text, respond with 'I don't know.'"  
        response=groq.chat.completions.create(model="openai/gpt-oss-120b", messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": usertext}])
        print(response.choices[0].message.content)
      
chat_with_groq(text)