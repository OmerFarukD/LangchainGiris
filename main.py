from google import  genai
from dotenv import load_dotenv
import os
load_dotenv()
api_anahtari = os.getenv("GEMINI_APISI")

client = genai.Client(api_key=api_anahtari)

soru = 'C# da for döngüleri nasıl çalışır.'

cevap = client.models.generate_content(model= "gemini-2.5-flash",contents=soru)


print(cevap.text)