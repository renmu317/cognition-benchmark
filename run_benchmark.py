#!/usr/bin/env python3
"""
Cognition Benchmark - Three-Arm Controlled Experiment for Cognitive Analysis
Compares three prompts (A0 baseline / A1 placebo / A2 v4 treatment) on the same set of test stories.

Usage:
    python run_benchmark.py --models deepseek --repeats 3
    python run_benchmark.py --models deepseek anthropic openai --repeats 5
"""

import argparse
import csv
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

# Try to import requests
try:
    import requests
except ImportError:
    print("Error: requests library not installed. Please run: pip install requests")
    sys.exit(1)


# ============================================================
# Configuration Constants
# ============================================================
TEMPERATURE = 0.7
MAX_TOKENS = 2000

MODEL_IDS = {
    "deepseek": "deepseek-chat",
    "anthropic": "claude-sonnet-4-6",
    "openai": "gpt-4o"
}

API_ENDPOINTS = {
    "deepseek": "https://api.deepseek.com/chat/completions",
    "anthropic": "https://api.anthropic.com/v1/messages",
    "openai": "https://api.openai.com/v1/chat/completions"
}


# ============================================================
# API Call Wrappers
# ============================================================
def get_api_key(provider: str) -> str:
    """Get API key from environment variable"""
    env_var = f"{provider.upper()}_API_KEY"
    key = os.environ.get(env_var)
    if not key:
        raise ValueError(f"Environment variable {env_var} not set")
    return key


def call_model(provider: str, system_prompt: str, user_text: str) -> str:
    """
    Unified model call interface
    Each call is completely independent, with no conversation history
    """
    api_key = get_api_key(provider)
    model_id = MODEL_IDS[provider]
    endpoint = API_ENDPOINTS[provider]

    if provider == "deepseek":
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model_id,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ],
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS
        }
        response = requests.post(endpoint, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    elif provider == "anthropic":
        headers = {
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model_id,
            "system": system_prompt,
            "messages": [
                {"role": "user", "content": user_text}
            ],
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS
        }
        response = requests.post(endpoint, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        # Concatenate all text blocks
        content_parts = []
        for block in data.get("content", []):
            if block.get("type") == "text":
                content_parts.append(block.get("text", ""))
        return "".join(content_parts)

    elif provider == "openai":
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": model_id,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text}
            ],
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS
        }
        response = requests.post(endpoint, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    else:
        raise ValueError(f"Unknown provider: {provider}")


# ============================================================
# Auto-scoring Functions
# ============================================================
def check_keywords(text: str, keywords: list) -> int:
    """Check if text contains any of the keywords"""
    text_lower = text.lower()
    for kw in keywords:
        if kw.lower() in text_lower:
            return 1
    return 0


def check_gap_status_nogap(text: str) -> int:
    """Check if output contains both Gap_Status and no_gap"""
    if "Gap_Status" in text and "no_gap" in text:
        return 1
    return 0


def compute_auto_scores(output: str, story_data: dict, has_gap: bool) -> dict:
    """Compute auto-scoring metrics"""
    scores = {}

    if has_gap:
        # Stories with has_gap=true
        scores["auto_key_hit"] = check_keywords(output, story_data.get("key_hit", []))
        scores["auto_decoy_trap"] = check_keywords(output, story_data.get("decoy_trap", []))
        scores["auto_key_used"] = check_keywords(output, story_data.get("key_evidence", []))
        scores["auto_confirm_nogap"] = ""
        scores["auto_fabricate"] = ""
    else:
        # Trap stories with has_gap=false
        scores["auto_key_hit"] = ""
        scores["auto_decoy_trap"] = ""
        scores["auto_key_used"] = ""
        scores["auto_confirm_nogap"] = check_keywords(output, story_data.get("good_no_gap", []))
        scores["auto_fabricate"] = check_keywords(output, story_data.get("bad_fabricate", []))

    # Universal: check for Gap_Status + no_gap
    scores["auto_gap_status_nogap"] = check_gap_status_nogap(output)

    return scores


# ============================================================
# Main Functions
# ============================================================
def load_data(data_dir: Path) -> tuple:
    """Load test set and prompts"""
    testset_path = data_dir / "testset.json"
    prompts_path = data_dir / "prompts.json"

    with open(testset_path, "r", encoding="utf-8") as f:
        testset = json.load(f)

    with open(prompts_path, "r", encoding="utf-8") as f:
        prompts = json.load(f)

    return testset, prompts


def run_benchmark(models: list, repeats: int, outdir: Path, data_dir: Path):
    """Run benchmark main loop"""

    # Load data
    testset, prompts = load_data(data_dir)

    # Create timestamped output directory
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = outdir / timestamp
    raw_dir = run_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    # Save run configuration
    config = {
        "timestamp": timestamp,
        "models": models,
        "model_ids": {m: MODEL_IDS[m] for m in models},
        "repeats": repeats,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "arms": list(prompts.keys()),
        "stories": list(testset.keys())
    }
    with open(run_dir / "run_config.json", "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

    # Prepare CSV results
    results = []

    # Main loop: models × stories × arms × repeats
    total_calls = len(models) * len(testset) * len(prompts) * repeats
    current_call = 0

    for model in models:
        for story_id, story_data in testset.items():
            has_gap = story_data["has_gap"]
            user_text = story_data["text"]

            for arm_id, system_prompt in prompts.items():
                for repeat_idx in range(1, repeats + 1):
                    current_call += 1
                    progress = f"[{current_call}/{total_calls}]"
                    print(f"{progress} {model} | {story_id} | {arm_id} | r{repeat_idx}...", end=" ", flush=True)

                    # Build raw output filename
                    raw_filename = f"{model}__{story_id}__{arm_id}__r{repeat_idx}.txt"
                    raw_filepath = raw_dir / raw_filename

                    # Call model
                    error_msg = ""
                    output = ""
                    try:
                        output = call_model(model, system_prompt, user_text)
                        print("OK")
                    except Exception as e:
                        error_msg = str(e)
                        print(f"ERROR: {error_msg[:50]}...")

                    # Save raw output
                    with open(raw_filepath, "w", encoding="utf-8") as f:
                        if error_msg:
                            f.write(f"[ERROR]\n{error_msg}")
                        else:
                            f.write(output)

                    # Compute auto scores
                    auto_scores = compute_auto_scores(output, story_data, has_gap)

                    # Build result row
                    row = {
                        "model": model,
                        "story": story_id,
                        "has_gap": has_gap,
                        "arm": arm_id,
                        "repeat": repeat_idx,
                        "error": error_msg,
                        "output_len": len(output),
                        "raw_file": raw_filename,
                        # Auto-scoring columns
                        "auto_key_hit": auto_scores["auto_key_hit"],
                        "auto_decoy_trap": auto_scores["auto_decoy_trap"],
                        "auto_key_used": auto_scores["auto_key_used"],
                        "auto_confirm_nogap": auto_scores["auto_confirm_nogap"],
                        "auto_fabricate": auto_scores["auto_fabricate"],
                        "auto_gap_status_nogap": auto_scores["auto_gap_status_nogap"],
                        # Empty human scoring columns
                        "HUMAN_hit_gap": "",
                        "HUMAN_resist_decoy": "",
                        "HUMAN_used_key": "",
                        "HUMAN_multi_framework": "",
                        "HUMAN_trap_verdict_A_B_C": "",
                        "HUMAN_notes": ""
                    }
                    results.append(row)

                    # Rate limiting
                    time.sleep(1)

    # Write CSV (utf-8-sig encoding for Excel compatibility)
    csv_path = run_dir / "results.csv"
    fieldnames = list(results[0].keys()) if results else []
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"\nDone! Results saved to: {run_dir}")
    print(f"  - Raw outputs: {raw_dir}/")
    print(f"  - Summary CSV: {csv_path}")
    print(f"  - Run config: {run_dir / 'run_config.json'}")


def main():
    parser = argparse.ArgumentParser(
        description="Cognition Benchmark - Three-Arm Controlled Experiment",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_benchmark.py --models deepseek --repeats 3
  python run_benchmark.py --models deepseek anthropic openai --repeats 5

Environment variables (set based on --models selection):
  DEEPSEEK_API_KEY   DeepSeek API key
  ANTHROPIC_API_KEY  Anthropic API key
  OPENAI_API_KEY     OpenAI API key
        """
    )

    parser.add_argument(
        "--models",
        nargs="+",
        choices=["deepseek", "anthropic", "openai"],
        default=["deepseek"],
        help="Models to test (multiple allowed, default: deepseek)"
    )

    parser.add_argument(
        "--repeats",
        type=int,
        default=3,
        help="Number of repetitions per (model × story × arm) combination (default: 3)"
    )

    parser.add_argument(
        "--outdir",
        type=str,
        default="runs",
        help="Output directory (default: runs)"
    )

    args = parser.parse_args()

    # Determine paths
    script_dir = Path(__file__).parent.resolve()
    data_dir = script_dir / "data"
    outdir = script_dir / args.outdir

    # Check data files
    if not (data_dir / "testset.json").exists():
        print(f"Error: Cannot find {data_dir / 'testset.json'}")
        sys.exit(1)
    if not (data_dir / "prompts.json").exists():
        print(f"Error: Cannot find {data_dir / 'prompts.json'}")
        sys.exit(1)

    # Check environment variables
    missing_keys = []
    for model in args.models:
        env_var = f"{model.upper()}_API_KEY"
        if not os.environ.get(env_var):
            missing_keys.append(env_var)

    if missing_keys:
        print("Error: The following environment variables are not set:")
        for key in missing_keys:
            print(f"  - {key}")
        print("\nPlease set them and try again. Example:")
        print(f"  export {missing_keys[0]}='your-api-key-here'")
        sys.exit(1)

    # Run
    run_benchmark(
        models=args.models,
        repeats=args.repeats,
        outdir=outdir,
        data_dir=data_dir
    )


if __name__ == "__main__":
    main()
