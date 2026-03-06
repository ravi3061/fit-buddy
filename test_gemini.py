import google.generativeai as genai
import sys

keys = [
    ("app/ai_generator.py", "AIzaSyCKhGGgrFlWDwqoFJn1G_LRaQLT9K5IvQ4"),
    ("app/updated_plan.py", "AIzaSyCJY2-CZSzRVu4rI2gtzNfb2Hk5Tm0H4PY")
]

for file, key in keys:
    print(f"Testing key for {file}...")
    genai.configure(api_key=key)
    model = genai.GenerativeModel('gemini-2.0-flash')
    try:
        response = model.generate_content('Hello, are you working?')
        print(f"✅ SUCCESS: {file} is working! Response: {response.text[:50]}\n")
    except Exception as e:
        print(f"❌ ERROR: {file} failed. Reason: {e}\n")
