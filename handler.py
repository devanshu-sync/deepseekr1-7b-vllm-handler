import runpod
import requests
import os

VLLM_API_URL = os.getenv("VLLM_API_URL", "http://127.0.0.1:8000/v1/completions")
MODEL_NAME = os.getenv("MODEL_NAME", "deepseek-ai/DeepSeek-R1-Distill-Qwen-7B")

def handler(event):
    try:
        prompt = event["input"].get("prompt", "Hello from DeepSeek vLLM!")
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "max_tokens": event["input"].get("max_tokens", 256),
            "temperature": event["input"].get("temperature", 0.7)
        }
        response = requests.post(VLLM_API_URL, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return {"output": data["choices"][0]["text"].strip()}
    except Exception as e:
        return {"error": str(e)}

runpod.serverless.start({"handler": handler})
