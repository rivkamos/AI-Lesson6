import os
import google.genai as genai

# Check if API key is set
api_key = os.getenv("GOOGLE_API_KEY")
print(f"API Key set: {bool(api_key)}")
print(f"API Key value: {api_key[:20]}..." if api_key else "No API key")

# Try to initialize client
try:
    client = genai.Client(api_key=api_key)
    print("✅ Client initialized successfully")

    # Try a simple API call
    print("\nTrying a simple API call...")
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents="Hello, say 'test successful' in one sentence"
    )
    print(f"✅ Response: {response.text}")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
