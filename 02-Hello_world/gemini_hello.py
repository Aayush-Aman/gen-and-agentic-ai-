from google import genai


client =genai.Client(
    api_key="AIzaSyB0WyPddYBwut2UGntazsY8GGigHshnGfY"
)

response=client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Tell me one beautiful shayri in hindi "
)
print(response.text)