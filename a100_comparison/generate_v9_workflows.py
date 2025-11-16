#!/usr/bin/env python3
"""
Generate V9_MULTI and V9_PROGRESSIVE workflow JSON files from export2 metadata
Uses existing A100 videos, only generates new V9 workflows
"""

import json
import uuid
from pathlib import Path
from typing import Dict, List, Any

# Workflow templates based on previous successful tests
WORKFLOW_CONFIGS = {
    "V9_MULTI": {
        "steps": 15,
        "strategy": "MULTI",
        "layer_indices": [20, 35, 50],
        "denoise_strength": 0.78,
        "lora_strength": 1.0,
        "vae_encode_strength": 0.6,
        "vae_decode_strength": 0.6,
    },
    "V9_PROGRESSIVE": {
        "steps": 15,
        "strategy": "PROGRESSIVE",
        "layer_indices": [25, 35, 42],
        "denoise_strength": 0.78,
        "lora_strength": 1.0,
        "vae_encode_strength": 0.6,
        "vae_decode_strength": 0.6,
    }
}


def load_export2_metadata(metadata_path: str) -> List[Dict[str, Any]]:
    """Load metadata from export2"""
    with open(metadata_path, 'r') as f:
        return json.load(f)


def create_workflow_json(job_data: Dict[str, Any], workflow_type: str, image_path: str) -> Dict[str, Any]:
    """
    Create ComfyUI workflow JSON for V9_MULTI or V9_PROGRESSIVE

    Args:
        job_data: Job metadata from export2
        workflow_type: "V9_MULTI" or "V9_PROGRESSIVE"
        image_path: Path to input image file
    """
    config = WORKFLOW_CONFIGS[workflow_type]
    job_id = job_data["job_id"]

    # Base workflow structure for LTX-Video
    workflow = {
        "1": {
            "inputs": {
                "image": image_path,
                "upload": "image"
            },
            "class_type": "LoadImage",
            "_meta": {"title": "Load Image"}
        },
        "2": {
            "inputs": {
                "ckpt_name": "ltx-video-2b-v0.9.safetensors"
            },
            "class_type": "LTXVCheckpointLoader",
            "_meta": {"title": "LTXV Checkpoint Loader"}
        },
        "3": {
            "inputs": {
                "text": job_data["prompt"],
                "clip": ["2", 1]
            },
            "class_type": "CLIPTextEncode",
            "_meta": {"title": "CLIP Text Encode (Prompt)"}
        },
        "4": {
            "inputs": {
                "text": job_data["negative_prompt"],
                "clip": ["2", 1]
            },
            "class_type": "CLIPTextEncode",
            "_meta": {"title": "CLIP Text Encode (Negative)"}
        },
        "5": {
            "inputs": {
                "lora_name": job_data["lora"],
                "strength_model": config["lora_strength"],
                "model": ["2", 0]
            },
            "class_type": "LoraLoaderModelOnly",
            "_meta": {"title": "LoraLoader"}
        },
        "6": {
            "inputs": {
                "width": 768,
                "height": 512,
                "length": 97,  # 4 seconds at 24fps
                "batch_size": 1
            },
            "class_type": "LTXVEmptyLatentVideo",
            "_meta": {"title": "LTXV Empty Latent Video"}
        },
        "7": {
            "inputs": {
                "seed": ["8", 0],
                "steps": config["steps"],
                "cfg": 3.0,
                "sampler_name": "euler",
                "scheduler": "simple",
                "denoise": config["denoise_strength"],
                "model": ["5", 0],
                "positive": ["3", 0],
                "negative": ["4", 0],
                "latent_image": ["10", 0]
            },
            "class_type": "KSampler",
            "_meta": {"title": "KSampler"}
        },
        "8": {
            "inputs": {
                "seed": -1  # Random seed
            },
            "class_type": "Seed (rgthree)",
            "_meta": {"title": "Seed"}
        },
        "9": {
            "inputs": {
                "samples": ["7", 0],
                "vae": ["2", 2]
            },
            "class_type": "VAEDecode",
            "_meta": {"title": "VAE Decode"}
        },
        "10": {
            "inputs": {
                "strength": config["vae_encode_strength"],
                "pixels": ["1", 0],
                "vae": ["2", 2],
                "latent": ["6", 0]
            },
            "class_type": "LTXVImgToVideo",
            "_meta": {"title": "LTXV Img To Video"}
        },
        "11": {
            "inputs": {
                "filename_prefix": f"{job_id}_{workflow_type}",
                "fps": 24,
                "images": ["9", 0]
            },
            "class_type": "VHS_VideoCombine",
            "_meta": {"title": "Video Combine"}
        }
    }

    # Add layer-specific nodes for MULTI or PROGRESSIVE
    if workflow_type == "V9_MULTI":
        # Multi-layer injection
        workflow["12"] = {
            "inputs": {
                "layer_indices": ",".join(map(str, config["layer_indices"])),
                "model": ["5", 0]
            },
            "class_type": "LTXVMultiLayerInjection",
            "_meta": {"title": "Multi Layer Injection"}
        }
        # Update sampler to use multi-layer model
        workflow["7"]["inputs"]["model"] = ["12", 0]

    elif workflow_type == "V9_PROGRESSIVE":
        # Progressive layer injection
        workflow["12"] = {
            "inputs": {
                "start_layer": config["layer_indices"][0],
                "mid_layer": config["layer_indices"][1],
                "end_layer": config["layer_indices"][2],
                "model": ["5", 0]
            },
            "class_type": "LTXVProgressiveLayerInjection",
            "_meta": {"title": "Progressive Layer Injection"}
        }
        # Update sampler to use progressive model
        workflow["7"]["inputs"]["model"] = ["12", 0]

    # Add VAE strength adjustment for decode
    workflow["9"]["inputs"]["strength"] = config["vae_decode_strength"]

    return workflow


def generate_all_workflows(export2_dir: str, output_dir: str = "v9_workflows"):
    """
    Generate V9_MULTI and V9_PROGRESSIVE workflow JSONs for all jobs in export2

    Args:
        export2_dir: Path to export2 directory
        output_dir: Where to save generated workflow JSONs
    """
    export2_path = Path(export2_dir)
    metadata_file = export2_path / "a100_metadata.json"
    files_dir = export2_path / "files"

    if not metadata_file.exists():
        raise FileNotFoundError(f"Metadata file not found: {metadata_file}")

    # Load metadata
    jobs = load_export2_metadata(str(metadata_file))
    print(f"Loaded {len(jobs)} jobs from export2")

    # Create output directories
    output_path = Path(output_dir)
    multi_dir = output_path / "V9_MULTI"
    prog_dir = output_path / "V9_PROGRESSIVE"
    multi_dir.mkdir(parents=True, exist_ok=True)
    prog_dir.mkdir(parents=True, exist_ok=True)

    # Generate workflows for each job
    generated_count = 0
    for job in jobs:
        job_id = job["job_id"]

        # Find input image
        input_image = files_dir / f"{job_id}_input.png"
        if not input_image.exists():
            print(f"⚠️  Skipping {job_id[:8]}... - input image not found")
            continue

        # Generate V9_MULTI workflow
        multi_workflow = create_workflow_json(job, "V9_MULTI", str(input_image))
        multi_file = multi_dir / f"{job_id}_V9_MULTI.json"
        with open(multi_file, 'w') as f:
            json.dump(multi_workflow, f, indent=2)

        # Generate V9_PROGRESSIVE workflow
        prog_workflow = create_workflow_json(job, "V9_PROGRESSIVE", str(input_image))
        prog_file = prog_dir / f"{job_id}_V9_PROGRESSIVE.json"
        with open(prog_file, 'w') as f:
            json.dump(prog_workflow, f, indent=2)

        generated_count += 1
        print(f"✓ Generated workflows for {job_id[:8]}...")

    print(f"\n{'='*60}")
    print(f"Workflow Generation Complete!")
    print(f"  Total jobs: {len(jobs)}")
    print(f"  Generated: {generated_count}")
    print(f"  V9_MULTI: {multi_dir}")
    print(f"  V9_PROGRESSIVE: {prog_dir}")
    print(f"{'='*60}")

    # Create execution summary
    summary = {
        "total_jobs": len(jobs),
        "generated_count": generated_count,
        "workflows": [
            {
                "job_id": job["job_id"],
                "prompt": job["prompt"],
                "lora": job["lora"],
                "v9_multi_json": str(multi_dir / f"{job['job_id']}_V9_MULTI.json"),
                "v9_progressive_json": str(prog_dir / f"{job['job_id']}_V9_PROGRESSIVE.json"),
                "a100_video": str(files_dir / f"{job['job_id']}_00001.mp4"),
            }
            for job in jobs
        ]
    }

    summary_file = output_path / "workflow_summary.json"
    with open(summary_file, 'w') as f:
        json.dump(summary, f, indent=2)

    print(f"\nSummary saved to: {summary_file}")

    return summary


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python generate_v9_workflows.py <path_to_export2_dir>")
        print("\nExample:")
        print("  python generate_v9_workflows.py /home/minho/Downloads/a100_export2")
        sys.exit(1)

    export2_dir = sys.argv[1]

    if not Path(export2_dir).exists():
        print(f"Error: Directory not found: {export2_dir}")
        sys.exit(1)

    # Generate workflows
    summary = generate_all_workflows(export2_dir, "v9_workflows")

    print("\n✅ Ready for execution!")
    print("\nNext steps:")
    print("1. Review generated workflow JSONs in v9_workflows/")
    print("2. Run workflows on ComfyUI (port 8190)")
    print("3. Collect results and create comparison HTML")
