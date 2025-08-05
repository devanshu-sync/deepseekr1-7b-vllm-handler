# DeepSeek vLLM + RunPod + FastAPI Handler

This repo runs:
- vLLM API for DeepSeek-R1-7B model
- RunPod serverless handler to process jobs

## How it works:
1. `start.sh` runs vLLM and the handler in one container
2. Handler sends prompts to vLLM locally
3. Returns structured output

### Build & Deploy
- Push to GitHub
- Deploy custom container on RunPod
