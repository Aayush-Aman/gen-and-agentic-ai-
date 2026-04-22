import tiktoken
encoder=tiktoken.encoding_for_model("gpt-4o")

text="Heyy Aayush! How're you :)"

tokens=encoder.encode(text);
print(f"tokens are {tokens}")