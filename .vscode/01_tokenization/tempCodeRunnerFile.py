from transformers import AutoTokenizer 
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
text = "Hello ! My self Saloni Panwar ."
tokens = tokenizer.tokenize(text)
print("Tokens :",input_ids)