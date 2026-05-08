import google.generativeai as genai

API_KEY = "AIzaSyCQhBLszGDf3AuMipuOd706y6yH1MA3V4A"

genai.configure(api_key=API_KEY)

models = genai.list_models()

for model in models:
    print(model.name)