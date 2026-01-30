import argparse
import glob
from pathlib import Path
from .config import STYLES, BUDGETS
from .experiment import run_experiment, run_ablation, save_results

def main():
    p = argparse.ArgumentParser(description="Pet Portrait Prompt Optimizer")
    p.add_argument("--image", type=str, help="Single image path")
    p.add_argument("--images-dir", type=str, default="data/pets", help="Directory of images")
    p.add_argument("--style", type=str, default="dutch_chiaroscuro", choices=list(STYLES.keys()))
    p.add_argument("--budget", type=str, default="small", choices=list(BUDGETS.keys()))
    p.add_argument("--ablation", action="store_true", help="Run full ablation study")
    p.add_argument("--limit", type=int, default=1, help="Max images to process")
    p.add_argument("--out", type=str, default="outputs", help="Output directory")
    args = p.parse_args()
    
    if args.image:
        images = [args.image]
    else:
        images = sorted(glob.glob(f"{args.images_dir}/*.*"))[:args.limit]
    
    if not images:
        print(f"No images found")
        return
    
    print(f"Processing {len(images)} image(s)")
    
    all_results = []
    for img in images:
        print(f"\n--- {Path(img).name} ---")
        if args.ablation:
            results = run_ablation(img, args.style, args.out)
        else:
            results = [run_experiment(img, args.style, args.budget, out_dir=args.out)]
            print(f"Generated: {results[0].output_path} | {results[0].prompt_chars} chars | {results[0].prompt_tokens} tokens")
        all_results.extend(results)
    
    save_results(all_results, f"{args.out}/results.json")
    
    print(f"\n=== Summary ===")
    print(f"Total generations: {len(all_results)}")
    print(f"Avg prompt chars: {sum(r.prompt_chars for r in all_results) / len(all_results):.0f}")
    print(f"Avg prompt tokens: {sum(r.prompt_tokens for r in all_results) / len(all_results):.0f}")
    print(f"Avg gen time: {sum(r.generation_time for r in all_results) / len(all_results):.1f}s")

if __name__ == "__main__":
    main()
