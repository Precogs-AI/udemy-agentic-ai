import tiktoken

# To get the tokeniser corresponding to a specific model in the OpenAI API:
enc = tiktoken.encoding_for_model("gpt-4o")

text="hey i am Abhishek Sahni, How are you?"
tokens = enc.encode(text)
print(f"Number of tokens used: {len(tokens)}")
print(tokens)

# To convert tokens back to text:
print(enc.decode(tokens))