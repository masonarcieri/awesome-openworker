# Local models

OpenWorker runs fine with no cloud key at all. The model runs on your hardware, OpenWorker supplies the agent loop and the tools. The catch: an agent is only as good as the model's tool calling, and a few server settings decide whether that works.

## The one rule

**The model has to support tool calling, and the server has to have it switched on.** Plain chat isn't enough. If a model replies with a blob of JSON describing a tool call instead of actually reading the file, or says "I would now open the file…" and stops, it isn't calling tools.

On Ollama, the [tools filter](https://ollama.com/search?c=tools) lists models that support it.

## Ollama

1. Install [Ollama](https://ollama.com) and pull a tool-capable model.
2. In OpenWorker: **Settings → Models & Keys**, under **On your own hardware**, open **Ollama** and connect. The default address is `http://127.0.0.1:11434`.
3. Pick the model in the composer and try something small first, like "read notes.md and summarize it".

### The context window trap

This is the reason most "local models are dumb in OpenWorker" posts exist.

Ollama's OpenAI-style endpoint doesn't let a client set the context size, so a request gets Ollama's default, which on a machine with less than about 24 GB of VRAM is 4,096 tokens. OpenWorker's system prompt plus tool definitions is around 6 to 7 thousand tokens on its own. Ollama then quietly cuts the prompt down to fit, keeping the end and throwing away the start, which is exactly where the instructions and the tools are. The model never sees them.

OpenWorker's current code fixes this itself: it talks to Ollama's native API and asks for a window sized to the memory the model loads into (your NVIDIA card's VRAM if you have one, otherwise system RAM), never above what the model was trained on:

| Memory | Window OpenWorker asks for |
| --- | --- |
| up to 16 GB | 16K |
| up to 32 GB | 32K |
| up to 64 GB | 64K |
| more | 128K |

If a `num_ctx` is pinned in the model's Modelfile, that wins. To cap it lower (say your GPU is small), set `OPENWORKER_OLLAMA_NUM_CTX` before starting the app.

If your installed version doesn't have that fix yet and the model acts lost, give Ollama a bigger window yourself. Either start the server with a larger default:

```sh
OLLAMA_CONTEXT_LENGTH=32768 ollama serve
```

or bake it into a copy of the model:

```sh
cat > Modelfile <<'EOF'
FROM qwen3:14b
PARAMETER num_ctx 32768
EOF
ollama create qwen3-32k -f Modelfile
```

Then pick `qwen3-32k` in OpenWorker. Swap in whatever model you use. Bigger windows cost memory, so go up in steps.

## Other servers

Each one is its own provider under **On your own hardware**. Give it the address, and an API key only if you started the server with one.

| Server | Default address | Make tool calling work |
| --- | --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `http://localhost:8080` | Tool calls go through the model's chat template (`--jinja`, on by default). A template with no tool support can't do agent work |
| [vLLM](https://github.com/vllm-project/vllm) | `http://localhost:8000` | Start with `--enable-auto-tool-choice --tool-call-parser <name>`. The parser name is on the model's Hugging Face card. OpenWorker checks on connect and tells you if it's missing |
| [LM Studio](https://lmstudio.ai) | `http://localhost:1234` | Start the server from the Developer tab or `lms server start` |
| [Jan](https://jan.ai) | `http://127.0.0.1:1337` | Settings → Local API Server, pick the model, Start Server |
| [Docker Model Runner](https://docs.docker.com/ai/model-runner/) | `http://localhost:12434/engines` | Docker Desktop → Settings → AI, turn on Model Runner with TCP host access |
| [mlx-lm](https://github.com/ml-explore/mlx-lm) | `http://127.0.0.1:8080` | Apple Silicon only. Same port as llama.cpp, so run one of them on another port |

Context size for these is set when the server starts (`-c` for llama.cpp, `--max-model-len` for vLLM, the load settings in LM Studio). OpenWorker reads it and sizes auto-compaction to it, but can't change it. Example starts:

```sh
llama-server -m model.gguf --alias my-model -c 65536 -ngl 99 --port 8080
```

```sh
vllm serve <model> --enable-auto-tool-choice --tool-call-parser <parser> --max-model-len 65536 --host 0.0.0.0 --port 8000
```

Bonus: a model Ollama already downloaded can be served by llama.cpp directly. The files under `~/.ollama/models/blobs` are GGUF.

## Model ids in the CLI

`openworker run --model <provider>:<id>`, where provider is `ollama`, `llamacpp`, `vllm`, `lmstudio`, `jan`, `docker` or `mlx`:

```sh
openworker run --model llamacpp:my-model --prompt "Summarize README.md in five bullets"
```

## A model server on another computer

Got a gaming PC with a big GPU and a laptop without one? Run the model server on the PC and point the laptop's provider at the PC's LAN or [Tailscale](https://tailscale.com) address. Only inference moves; your files and tools stay on the laptop. Make the server listen beyond localhost (`OLLAMA_HOST=0.0.0.0 ollama serve`, `--host 0.0.0.0` for llama.cpp and vLLM) and keep it off the public internet.

`localhost` always means "the computer making the request". If a coworker runs on a [remote machine](linux-and-servers.md), `localhost:11434` is that machine, not your laptop.

## Is it actually private?

Local inference keeps the prompt and your files' contents on your hardware. Tools can still reach the network: web search, connected apps, `git push`, package installs. Turn on the [sandbox](https://openworker.com/docs/desktop/sandbox/) with "only the sites you allow" if you want an actual wall.

## Official docs

- [Local models](https://openworker.com/docs/desktop/local-models/)
- [Every local server, in detail](https://github.com/andrewyng/openworker/blob/main/docs/local-servers.md)
