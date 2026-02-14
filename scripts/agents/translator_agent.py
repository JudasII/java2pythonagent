import yaml
from smolagents import LiteLLMModel, ToolCallingAgent

from tools.io_tools import readfile, writefile, listfiles

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:4b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)
with open("../../prompts/translator/lean_translator.yaml", 'r') as stream:
    prompt_templates = yaml.safe_load(stream)

agent = ToolCallingAgent(
    model=model,
    tools=[readfile, writefile, listfiles],
    stream_outputs=True,
    prompt_templates=prompt_templates,
)

print(agent.run("there is a  .java file to translate, please take care of it"))
