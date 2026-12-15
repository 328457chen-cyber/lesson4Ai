# Step 0: run this file first. It checks that everything is ready.
# If something is missing, it tells you exactly what to do.

import os
import sys

MODEL = "gemini-2.5-flash-lite"
from google.genai import types
http_options = types.HttpOptions(client_args={"verify": False})


print("Python version:", sys.version.split()[0])
print("Python location:", sys.executable)

try:
    from google import genai
except ImportError:
    print("PROBLEM: the google-genai library is not installed.")
    print("Run in the VS Code terminal:  python -m pip install google-genai")
    sys.exit()

if not os.environ.get("GEMINI_API_KEY"):
    print("PROBLEM: GEMINI_API_KEY was not found.")
    print('Run:  setx GEMINI_API_KEY "your-key"   then close and reopen VS Code.')
    sys.exit()

try:
    client = genai.Client(http_options=http_options)
    r = client.models.generate_content(model=MODEL, contents="Reply with the single word: OK")
    print("The model answered:", r.text)
    print("ALL GOOD - you are ready!")
except Exception as e:
    print("PROBLEM when calling the model. Copy this error to the AI:")
    print(e)
