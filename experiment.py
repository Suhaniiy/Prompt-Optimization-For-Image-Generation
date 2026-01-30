import json
import time
from pathlib import Path
from dataclasses import dataclass, asdict
from .config import STYLES, BUDGETS
from .prompt import build_prompt, estimate_tokens
from .vision import extract_attributes
from .generate import generate_image

@dataclass
class ExperimentResult:
    image_path: str
    style: str
    budget: str
    include_identity: bool
    include_negatives: bool
    use_long_style: bool
    prompt: str
    prompt_chars: int
    prompt_tokens: int
    output_path: str
    generation_time: float

def run_experiment(image_path: str, style: str, budget: str, include_identity: bool = True, include_negatives: bool = True, use_long_style: bool = False, out_dir: str = "outputs") -> ExperimentResult:
    attrs = extract_attributes(image_path) if include_identity else {}
    
    prompt = build_prompt(
        style_key=style,
        budget=budget,
        attrs=attrs,
        include_identity=include_identity,
        include_negatives=include_negatives,
        use_long_style=use_long_style
    )
    
    stem = Path(image_path).stem
    variant = f"{'id' if include_identity else 'noid'}_{'neg' if include_negatives else 'noneg'}_{'long' if use_long_style else 'short'}"
    out_path = f"{out_dir}/{stem}_{style}_{budget}_{variant}.png"
    
    start = time.time()
    result = generate_image(image_path, prompt, out_path)
    gen_time = time.time() - start
    
    return ExperimentResult(
        image_path=image_path,
        style=style,
        budget=budget,
        include_identity=include_identity,
        include_negatives=include_negatives,
        use_long_style=use_long_style,
        prompt=prompt,
        prompt_chars=len(prompt),
        prompt_tokens=estimate_tokens(prompt),
        output_path=result["output_path"],
        generation_time=gen_time
    )

def run_ablation(image_path: str, style: str = "dutch_chiaroscuro", out_dir: str = "outputs") -> list:
    results = []
    variants = [
        {"include_identity": True, "include_negatives": True, "use_long_style": False, "budget": "small"},
        {"include_identity": False, "include_negatives": True, "use_long_style": False, "budget": "small"},
        {"include_identity": True, "include_negatives": False, "use_long_style": False, "budget": "small"},
        {"include_identity": True, "include_negatives": True, "use_long_style": True, "budget": "small"},
        {"include_identity": True, "include_negatives": True, "use_long_style": False, "budget": "tiny"},
        {"include_identity": True, "include_negatives": True, "use_long_style": False, "budget": "medium"},
    ]
    
    for v in variants:
        r = run_experiment(image_path, style, out_dir=out_dir, **v)
        results.append(r)
        print(f"Generated: {r.output_path} | {r.prompt_chars} chars | {r.prompt_tokens} tokens | {r.generation_time:.1f}s")
    
    return results

def save_results(results: list, path: str = "outputs/results.json"):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    data = [asdict(r) for r in results]
    Path(path).write_text(json.dumps(data, indent=2))
    print(f"Saved: {path}")
