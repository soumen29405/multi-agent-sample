"""Sequential multi-agent research prototype using OpenAI."""
import json, os
from openai import OpenAI

def run(task, client=None, model=None):
    if not task.strip(): raise ValueError("Task cannot be empty")
    client = client or OpenAI()
    model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    outputs = {}
    stages = {
        "researcher": ("Identify key facts, questions and uncertainties. Do not invent sources.", task),
        "analyst": ("Analyze the research notes. Distinguish evidence from assumptions.", None),
        "reviewer": ("Review the analysis for gaps and unsupported claims. Produce a concise final answer.", None),
    }
    for role, (instruction, initial) in stages.items():
        context = initial if initial is not None else json.dumps(outputs, ensure_ascii=False)
        response = client.responses.create(model=model, instructions=instruction,
                                           input=context, max_output_tokens=500)
        outputs[role] = response.output_text
    return outputs

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("task")
    args = parser.parse_args()
    print(json.dumps(run(args.task), indent=2))
