"""Entry: one AI Shorts formula, at most 280 characters.

The gate checks /output/entry.txt is UTF-8 text of 1 to 280 characters, not only whitespace. The formula is written with no trailing newline so the file holds exactly the formula and nothing else.
"""
import os

TEXT = "0-2s: 06:00 alarm/wallet 'AI farmed, then broke' Loop: Kept cash? Caps: 1-word Inter mid, yellow=$ red=fail (focus). Beats: 0-2 Hook, 2-8 Wallet, 8-18 Logs 02/03:30/05, 18-24 Rehook '05:00 Glitch', 24-30 Payoff/Tomorrow? Tools: GPT/11Labs Adam/CapCut 1080x1920. Carry: 06:00 alarm"


def main() -> None:
    if not (1 <= len(TEXT) <= 280) or not TEXT.strip():
        raise ValueError("TEXT must be non-empty and between 1 and 280 characters.")

    output_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)

    print(f"Output path: {output_path}")
    print(f"Character count: {len(TEXT)}")


if __name__ == "__main__":
    main()
