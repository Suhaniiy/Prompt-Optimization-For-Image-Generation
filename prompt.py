from .config import STYLES, BUDGETS

def build_prompt(style_key: str, budget: str, attrs: dict = None, include_identity: bool = True, include_negatives: bool = True, use_long_style: bool = False) -> str:
    style = STYLES[style_key]["long" if use_long_style else "short"]
    budget_cfg = BUDGETS[budget]
    
    parts = [
        "Create a Renaissance oil portrait from this pet photo.",
        f"Style: {style}.",
        "Composition: half-body portrait, centered, 3/4 view."
    ]
    
    if include_identity and attrs:
        if attrs.get("species"): parts.append(f"Species: {attrs['species']}.")
        if attrs.get("coat_colors"): parts.append(f"Coat: {attrs['coat_colors']}.")
        if attrs.get("eye_color"): parts.append(f"Eyes: {attrs['eye_color']}.")
        if attrs.get("markings"): parts.append(f"Markings: {attrs['markings']}.")
    
    parts.append("Preserve pet identity: face shape, coat markings, eye color.")
    
    if include_negatives:
        parts.append("Avoid: text, watermark, extra limbs, distorted anatomy, cartoon style.")
    
    parts.append(budget_cfg["instruction"])
    
    prompt = " ".join(parts)
    if len(prompt) > budget_cfg["max_chars"]:
        prompt = prompt[:budget_cfg["max_chars"]-3] + "..."
    
    return prompt

def estimate_tokens(text: str) -> int:
    return len(text) // 4
