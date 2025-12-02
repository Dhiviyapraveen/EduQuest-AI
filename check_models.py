import google.generativeai as genai

# Configure with your API key
genai.configure(api_key="AIzaSyBPkBJnRpMu4aMcv_r1z928vEChRdX3WCY")

# List all available models
print("Available Gemini models:")
print("-" * 50)
for model in genai.list_models():
    if 'generateContent' in model.supported_generation_methods:
        print(f"Model: {model.name}")
        print(f"  Display name: {model.display_name}")
        print(f"  Supported methods: {model.supported_generation_methods}")
        print()
