
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

os.environ["HF_HOME"] = "D:/huggingface_cache"

llm = HuggingFacePipeline.from_model_id(
    model_id = "HuggingFaceTB/SmolLM2-360M-Instruct",
    task="text-generation",
    device=-1,
    pipeline_kwargs={
        "temperature": 2,
        "max_new_tokens": 100,
        "do_sample": False
    }
)

model = ChatHuggingFace(llm=llm)

result = model.invoke("What is the capital of India?")

print(result.content)
