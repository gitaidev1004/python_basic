from transformers import BertTokenizer, BertModel, GPT2Tokenizer, GPT2LMHeadModel, AutoTokenizer, AutoModel
import torch

# -----------------------------
# (1) BERT 실습
# -----------------------------
print("\n[ BERT 실습 ]")
bert_tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
bert_model = BertModel.from_pretrained("bert-base-uncased")

sentence = "I love natural language processing!"
tokens = bert_tokenizer(sentence, return_tensors="pt")
bert_outputs = bert_model(**tokens)
print("BERT 임베딩 출력 크기:", bert_outputs.last_hidden_state.shape)

# -----------------------------
# (2) GPT 실습
# -----------------------------
print("\n[ GPT-2 실습 ]")
gpt_tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
gpt_model = GPT2LMHeadModel.from_pretrained("gpt2")

input_text = "Artificial intelligence is"
input_ids = gpt_tokenizer.encode(input_text, return_tensors="pt")
gpt_output = gpt_model.generate(input_ids, max_length=20, num_return_sequences=1)
generated_text = gpt_tokenizer.decode(gpt_output[0], skip_special_tokens=True)
print("GPT 생성 문장:", generated_text)

# -----------------------------
# (3) Transformers 라이브러리 활용
# -----------------------------
print("\n[ Hugging Face Transformers 활용 ]")
model_name = "bert-base-uncased"
auto_tokenizer = AutoTokenizer.from_pretrained(model_name)
auto_model = AutoModel.from_pretrained(model_name)
print("사용할 모델:", model_name)