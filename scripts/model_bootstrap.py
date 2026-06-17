"""Bootstrap script for model orchestration in authorized environments.

Safety note: this script is limited to model download and metadata generation for
security research planning. It does not generate exploit payloads.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import requests

WMAP_URL = "https://raw.githubusercontent.com/rapid7/metasploit-framework/master/plugins/wmap.rb"
OLLAMA_DEFAULT_MODEL = "qwen2.5-coder:0.5b"


def run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def pull_ollama_model() -> str:
    model = os.getenv("OLLAMA_MODEL", OLLAMA_DEFAULT_MODEL)
    run(["ollama", "pull", model])
    return model


def fetch_training_seed() -> str:
    response = requests.get(WMAP_URL, timeout=20)
    response.raise_for_status()
    return response.text


def build_dataset(output_path: Path) -> None:
    seed = fetch_training_seed()
    dataset = {
        "source": WMAP_URL,
        "task": "extract_defensive_web_test_plan",
        "notes": "Authorized security validation only",
        "seed_excerpt": seed[:8000],
        "providers": {
            "openrouter_free": os.getenv("OPENROUTER_MODEL", "meta-llama/llama-3.3-8b-instruct:free"),
            "groq_free": os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
            "openai_paid": os.getenv("OPENAI_MODEL", "gpt-4.1"),
        },
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(dataset, indent=2), encoding="utf-8")


def main() -> None:
    model = pull_ollama_model()
    output_path = Path("artifacts/model_seed_dataset.json")
    build_dataset(output_path)
    print(f"Pulled Ollama model: {model}")
    print(f"Dataset generated: {output_path}")


if __name__ == "__main__":
    main()
