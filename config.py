from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).parent.parent
load_dotenv(ROOT / ".env")

STYLES = {
    "dutch_chiaroscuro": {
        "short": "17th c Dutch oil portrait, chiaroscuro, warm umbers, dark backdrop",
        "long": "Dutch Golden Age oil portrait, dramatic chiaroscuro lighting, warm umber palette, dark neutral background, painterly realistic rendering"
    },
    "high_renaissance": {
        "short": "High Renaissance oil portrait, soft daylight, balanced composition",
        "long": "Italian High Renaissance portrait, balanced composition, soft daylight modeling, rich restrained palette, fine glazing"
    },
    "northern_renaissance": {
        "short": "Northern Renaissance portrait, fine detail, crisp edges, muted jewel tones",
        "long": "Northern Renaissance realism, meticulous fur texture, crisp edges, muted jewel tones, calm interior background"
    }
}

BUDGETS = {
    "tiny": {"max_chars": 200, "instruction": "Ultra concise."},
    "small": {"max_chars": 400, "instruction": "Be concise."},
    "medium": {"max_chars": 600, "instruction": "Moderate detail allowed."}
}
