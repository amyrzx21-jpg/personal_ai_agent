import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent/".env", override=True)

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")
model = os.getenv("OPENAI_MODEL","openai/gpt-oss-20b")

print("basse url" , base_url)
print("model" , model)
print("api key " , bool(api_key))

client = OpenAI( 
    api_key = api_key,
    base_url = base_url)

try:
    response = client.chat.completions.create(
        model = model,
        messages =[
            {"role":"user",
             "content":"say hello in persion"}
        ]
    )
    print("\nSUCCESS:")
    print(response.choices[0].message.content)

except Exception as e :
    print("\nerror type:" ,type(e).__name__)
    print("error deateil:", str(e))

    if hasattr(e, "response"):
        print("response body:", e.response.text)