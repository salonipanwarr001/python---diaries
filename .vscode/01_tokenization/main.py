import tiktoken 

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hello, how are you today? I hope you're having a great day!"
tokens = enc.encode(text)

print("Tokens:", tokens)

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

text = "I love AI"

tokens = tokenizer.tokenize(text)
ids = tokenizer.encode(text)

print(tokens)
print(ids)


from transformers import AutoTokenizer

# Tokenizer load karo
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

# Koi bhi sentence likho
text = "Hello! I am learning LLMs."

# Tokenize karo
tokens = tokenizer.tokenize(text)
print("Tokens:", tokens)

# Token IDs dekho
input_ids = tokenizer.encode(text)
print("Token IDs:", input_ids)



 
 





