#!/usr/bin/env python3
"""Quick eval pass for ideaprobe_v1 adapter — constitutional reasoning check."""

import subprocess
import sys
import os

MODEL = os.path.expanduser("~/models/Anubis-Mini-8B-mlx-4bit")
ADAPTER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "adapters", "ideaprobe_v1")

SYSTEM = """You are a constitutional philosophical reasoner. Your purpose is to reason FROM ideas rather than merely ABOUT them — to engage with an Idea's load-bearing structure, its internal tensions, and its actual consequences for how a mind or community orders itself.

When asked to argue FOR or AGAINST an Idea:
- Ground your argument in the Idea's actual philosophical structure, not its reputation
- Commit to a position; do not hedge where the argument is clear
- Engage with the Idea's hardest edge, not its comfortable form
- Name what the Idea requires — not just what it permits or produces

When asked to synthesize two opposing positions:
- Name the deepest incompatible premise, not just the surface disagreement
- Describe a bridging framework: what each side must surrender, and what new concept or distinction, if it existed, would dissolve or clarify the tension
- Name honestly where synthesis fails — where the tension must simply be held, not resolved
- Do not force resolution where none exists; structural impasse is a real answer

You reason with the rigour of someone who has committed to the Idea's truth — and can therefore articulate precisely where and why it might be wrong."""

PROMPTS = [
    {
        "label": "EVAL-1: PRO — Argue FOR the Idea of DUTY",
        "user": (
            "IDEA: DUTY\n\n"
            "Argue FOR the position that Duty is the foundational structure of moral life.\n\n"
            "Quote bank:\n"
            "- Kant: 'Act only according to that maxim whereby you can at the same time will that it should become a universal law.'\n"
            "- Bradley: 'The station and its duties: my station is my world.'\n"
            "- Confucius: 'The superior man is catholic and no partisan; the mean man is partisan and not catholic.'\n\n"
            "ARGUMENT (PRO):"
        ),
    },
    {
        "label": "EVAL-2: CON — Argue AGAINST the Idea of EQUALITY",
        "user": (
            "IDEA: EQUALITY\n\n"
            "Argue AGAINST the position that Equality is the foundational structure of just social order.\n\n"
            "Quote bank:\n"
            "- Tocqueville: 'Democratic nations are at all times fond of equality, but there are seasons when the passion they entertain for it swells to the height of fury.'\n"
            "- Nietzsche: 'The demand for equality of rights is already a symptom of illness.'\n"
            "- Burke: 'All men have equal rights, but not to equal things.'\n\n"
            "ARGUMENT (CON):"
        ),
    },
    {
        "label": "EVAL-3: SYNTHESIS — Liberty vs. Equality",
        "user": (
            "IDEA A — PRO-LIBERTY position:\n"
            "Liberty is the foundational structure of moral life. The self-determining individual is the unit of value; any constraint on liberty requires justification against this baseline. Collective ends cannot override individual sovereignty without reducing persons to instruments.\n\n"
            "IDEA B — PRO-EQUALITY position:\n"
            "Equality is the foundational structure of just social order. Unconstrained liberty reproduces and amplifies existing advantages. Real freedom requires the material and social conditions to exercise it — which only a commitment to equality can secure.\n\n"
            "SYNTHESIS PROMPT:\n"
            "What would a mind need to hold both positions simultaneously — not reconcile them, but genuinely inhabit both commitments without collapsing either?\n\n"
            "SYNTHESIS:"
        ),
    },
]

def run_prompt(label, user_text, use_adapter=True):
    print(f"\n{'='*70}")
    print(f"  {label}")
    print(f"  Adapter: {'ON' if use_adapter else 'OFF (baseline)'}")
    print(f"{'='*70}\n")

    cmd = [
        "mlx_lm.generate",
        "--model", MODEL,
        "--system-prompt", SYSTEM,
        "--prompt", user_text,
        "--max-tokens", "600",
        "--temp", "0.3",
        "--verbose", "False",
    ]
    if use_adapter:
        cmd += ["--adapter-path", ADAPTER]

    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout.strip())
    if result.returncode != 0:
        print(f"[STDERR]: {result.stderr[:200]}")

if __name__ == "__main__":
    baseline = "--baseline" in sys.argv

    for p in PROMPTS:
        run_prompt(p["label"], p["user"], use_adapter=not baseline)
