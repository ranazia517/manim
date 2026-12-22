"""A small study helper: it reads your notes, asks three questions and checks your answers.

It uses a free model on your own computer:
  1. install Ollama from https://ollama.com and run: ollama pull qwen3.5:4b
  2. pip install openai
  3. python study_helper.py notes.txt
To use an online model, change base_url, api_key and MODEL.
"""
import json
import sys

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama", timeout=120, max_retries=2)
MODEL = "qwen3.5:4b"
RULES = "You are a kind tutor. Use only the notes. If the notes do not say it, say so."


def ask(prompt, fields):
    """Send one prompt, and get back a dictionary with exactly these fields."""
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": RULES}, {"role": "user", "content": prompt}],
        response_format={"type": "json_schema", "json_schema": {"name": "reply", "strict": True, "schema": {
            "type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}}},
        temperature=0, extra_body={"reasoning_effort": "none"},
    )
    return json.loads(reply.choices[0].message.content)


def main():
    notes = open(sys.argv[1], encoding="utf-8").read()
    questions = {"type": "array", "items": {"type": "string"}, "minItems": 3, "maxItems": 3}
    for question in ask(f"Notes:\n{notes}\n\nWrite three short questions.", {"questions": questions})["questions"]:
        answer = input(f"\n{question}\n> ")
        check = ask(f"Notes:\n{notes}\n\nQuestion: {question}\nStudent's answer: {answer}\nIs it right? Give one short hint.",
                    {"right": {"type": "boolean"}, "hint": {"type": "string"}})
        print("Right!" if check["right"] else "Not yet.", check["hint"])


if __name__ == "__main__":
    main()
