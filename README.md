# Agentic AI Workbench

Practice code and notebooks from learning LLM application development, in the order I worked
through them: LangChain fundamentals, tools, LangGraph, RAG, agents, memory and prompting.
Parts follow public courses; the larger projects are in separate repos.

| Folder | Topics |
|---|---|
| [`01-langchain`](01-langchain) | Chains, runnables, prompts, output parsers, structured output, document loaders, text splitters |
| [`02-langchain-models`](02-langchain-models) | Chat models, LLMs, embeddings (OpenAI / Hugging Face) |
| [`03-langgraph`](03-langgraph) | LangGraph workflows, conditional routing, parallel nodes, evaluator-optimizer loop, persistence (notebooks) |
| [`04-tools`](04-tools) | Built-in and custom tools, tool binding and calling |
| [`05-yt-rag`](05-yt-rag) | RAG over YouTube transcripts |
| [`06-agents`](06-agents) | Search agent |
| [`07-genai-practice`](07-genai-practice) | Tokenization, prompting styles, RAG, queue-based RAG, memory agent, voice agent, tool-calling agents ([details](07-genai-practice/README.md)) |

## Running anything

Each folder is self-contained: create a virtualenv, `pip install -r requirements.txt` where one
exists, and copy [`.env.example`](.env.example) to `.env` in that folder with your own keys.
No secrets are committed.

## Related projects
- [hybrid-rag-pipeline](https://github.com/YOUR-USERNAME/hybrid-rag-pipeline)
- [langgraph-multi-tool-chatbot](https://github.com/YOUR-USERNAME/langgraph-multi-tool-chatbot)
- [pdf-rag-agent](https://github.com/YOUR-USERNAME/pdf-rag-agent)

## License

[MIT](LICENSE)
