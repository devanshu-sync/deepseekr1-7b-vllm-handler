#!/bin/bash

python3 -m vllm.entrypoints.openai.api_server     --model deepseek-ai/DeepSeek-R1-Distill-Qwen-7B     --port 8000     --tensor-parallel-size 1     &

sleep 30

python3 handler.py
