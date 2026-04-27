
!pip install -U transformers accelerate

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

my_token ="YOUR_TOKEN"

model_name = "google/gemma-2-2b-it"


print("Model yükleniyor, bu biraz zaman alabilir...")
tokenizer = AutoTokenizer.from_pretrained(model_name, token=my_token)
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    token=my_token,
    torch_dtype=torch.float16,
    device_map="auto"
)

prompt = "Today I will learn about Transformers in the context of Deep Learning and NLP. Specifically, I want to know how the attention mechanism works."
inputs = tokenizer(prompt, return_tensors="pt").to(model.device)


outputs = model.generate(**inputs, max_new_tokens=100)


generated_text = tokenizer.decode(outputs[0], skip_special_tokens=True)

print("-" * 30)
print(generated_text)