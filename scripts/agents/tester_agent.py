import subprocess
from pathlib import Path

import yaml
from smolagents import LiteLLMModel, ToolCallingAgent

from tools.io_tools import readfile, writefile, listfiles
from tools.test_tools import run_tests

BASE_DIR = Path(__file__).resolve().parent.parent.parent

model = LiteLLMModel(
    model_id="ollama_chat/qwen3:4b",
    api_base="http://localhost:11434",
    num_ctx=8192,
)
with open("../../prompts/tester/tester_prompt.yaml", 'r') as stream:
    prompt_templates = yaml.safe_load(stream)

agent = ToolCallingAgent(
    model=model,
    tools=[readfile, writefile, listfiles, run_tests ],
    stream_outputs=True,
    prompt_templates=prompt_templates,
)

run = agent.run("translation completed, no tests yet, please take care of it")
print(run)

print(BASE_DIR)
path = BASE_DIR / "sandbox/outputs/test_bank_account.py"
result = subprocess.run(
    ["pytest", path, "-q", "--disable-warnings", "--maxfail=1"],
    capture_output=True,
    text=True
)

print({
    "exit_code": result.returncode,
    "stdout": result.stdout,
    "stderr": result.stderr
})

if result.returncode ==0:
    print("Success")

else :
    print("Fail")