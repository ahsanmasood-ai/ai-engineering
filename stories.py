from google import genai

client = genai.Client()
MODEL = "gemini-2.5-flash"  # use the Flash model name shown in AI Studio
text = open("requirement.txt").read()
resp = client.models.generate_content(
    model=MODEL,
    contents=f"Turn this requirement into 5 user stories as a numbered list:\n\n{text}",
)
print(resp.text)
