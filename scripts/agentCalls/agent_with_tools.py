from smolagents import CodeAgent, ToolCallingAgent, LiteLLMModel

from adapters.ollama_chat_model import OllamaChatModel
from prompts.system_prompt import AUTONOMOUS_AGENT_FINDS_FILES
from tools.io_tools import readfile, writefile, listfiles

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:4b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)

agent = CodeAgent(
    model=model,
    tools=[readfile, writefile, listfiles],
    stream_outputs=True,
)

print(agent.run("there is a  .java file to translate, please take care of it"))
