import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hello, how are you doing today?"
tokens = enc.encode(text)

print(f"Text: {text}")
print(f"Tokens: {tokens}")

decoded = enc.decode(tokens)
print(f"Decoded Text: {decoded}")