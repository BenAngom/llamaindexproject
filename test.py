import os 
import openai
from dotenv import load_dotenv

load_dotenv()

print("checking")


client = openai.OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ("GROQ_API_KEY")
    print(api_key)
)

