#!/usr/bin/env python3
"""
Extract job metadata from A100 jobs_history.json for workflow comparison testing
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Any

# New job IDs to test (19 jobs)
TARGET_JOB_IDS = [
    "629a33c7-d8c9-4fce-8863-aaf32d3674a1",
    "f09f8941-5ef6-45bc-b8d3-979573cf3f7f",
    "fe0ae8f8-4395-4c98-ad0c-e9a83ea6eb58",
    "5e4ecf4f-c94f-4d7e-8cdc-2918d97b72d5",
    "aea015a4-1b1d-46c5-be9b-73f3f16b586b",
    "b97ec7e5-4cfc-493a-89a7-e20ae21118a4",
    "a3b630a0-11ac-4ec0-89d4-2425aaf93be6",
    "4348520b-4404-4a6b-80eb-29636518ceed",
    "648a8b70-c445-43c2-88fe-e3e0662ccb32",
    "2b28c858-a9e3-42d3-8962-53cebbc4efe0",
    "ff9d1d25-dc4c-4373-9e09-fb295fc0ba7c",
    "cf120ba2-8722-434c-af43-55bb332454dd",
    "9fc5e8d8-9fe3-41f6-a02f-ed85d697edda",
    "29af943d-3439-4f49-a458-70e4db9f5918",
    "2997ffce-9b5d-4ace-bbe1-0dd050107991",
    "21920559-5d56-411a-aa2b-916b842dff9d",
    "efcbd2a1-3666-43ef-9630-a28e99a27b3f",
    "0e73c656-1a71-4fc2-8841-09d585c8b0d1",
    "aa1fc00a-f1a7-4d5c-897d-64aea0ed0e3e",
]


def extract_metadata(jobs_history_path: str, output_path: str = "extracted_metadata.json") -> None:
    """
    Extract metadata for target job IDs from jobs_history.json

    Args:
        jobs_history_path: Path to A100's jobs_history.json
        output_path: Where to save extracted metadata
    """
    # Load jobs history
    with open(jobs_history_path, 'r') as f:
        jobs_history = json.load(f)

    # Extract matching jobs
    extracted_jobs = {}
    found_count = 0

    for job_id in TARGET_JOB_IDS:
        if job_id in jobs_history:
            extracted_jobs[job_id] = jobs_history[job_id]
            found_count += 1
            print(f"✓ Found: {job_id[:8]}...")
        else:
            print(f"✗ Missing: {job_id[:8]}...")

    # Save extracted metadata
    with open(output_path, 'w') as f:
        json.dump(extracted_jobs, f, indent=2)

    print(f"\n{'='*60}")
    print(f"Extraction Summary:")
    print(f"  Target jobs: {len(TARGET_JOB_IDS)}")
    print(f"  Found: {found_count}")
    print(f"  Missing: {len(TARGET_JOB_IDS) - found_count}")
    print(f"  Output: {output_path}")
    print(f"{'='*60}")

    return extracted_jobs


def generate_workflow_configs(metadata: Dict[str, Any], output_dir: str = "workflows") -> None:
    """
    Generate workflow configuration files for each job

    Args:
        metadata: Extracted job metadata
        output_dir: Directory to save workflow configs
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    configs = []

    for job_id, job_data in metadata.items():
        config = {
            "job_id": job_id,
            "image_path": job_data.get("image_path", ""),
            "prompt": job_data.get("prompt", ""),
            "negative_prompt": job_data.get("negative_prompt", ""),
            "seed": job_data.get("seed", 0),
            # Will be filled with workflow-specific parameters
            "workflows": {
                "A100_CURRENT": {
                    "steps": 9,
                    "strategy": "SINGLE",
                    "layer_indices": [35],
                    "denoise_strength": 0.8,
                    "lora_strength": 1.0,
                },
                "V9_MULTI": {
                    "steps": 15,
                    "strategy": "MULTI",
                    "layer_indices": [20, 35, 50],
                    "denoise_strength": 0.78,
                    "lora_strength": 1.0,
                    "vae_encode": 0.6,
                    "vae_decode": 0.6,
                },
                "V9_PROGRESSIVE": {
                    "steps": 15,
                    "strategy": "PROGRESSIVE",
                    "layer_indices": [25, 35, 42],
                    "denoise_strength": 0.78,
                    "lora_strength": 1.0,
                    "vae_encode": 0.6,
                    "vae_decode": 0.6,
                },
            }
        }
        configs.append(config)

    # Save all configs
    config_file = output_path / "test_configs.json"
    with open(config_file, 'w') as f:
        json.dump(configs, f, indent=2)

    print(f"\nGenerated {len(configs)} workflow configs → {config_file}")

    return configs


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_job_metadata.py <path_to_jobs_history.json>")
        print("\nExample:")
        print("  python extract_job_metadata.py /path/to/A100/jobs_history.json")
        sys.exit(1)

    jobs_history_path = sys.argv[1]

    if not Path(jobs_history_path).exists():
        print(f"Error: File not found: {jobs_history_path}")
        sys.exit(1)

    # Extract metadata
    metadata = extract_metadata(jobs_history_path, "extracted_metadata.json")

    # Generate workflow configs
    if metadata:
        generate_workflow_configs(metadata, "workflows")
        print("\n✅ Ready for A100 testing!")
        print("\nNext steps:")
        print("1. Copy extracted_metadata.json to A100 instance")
        print("2. Copy workflows/test_configs.json to A100 instance")
        print("3. Run workflow comparison tests on A100")
