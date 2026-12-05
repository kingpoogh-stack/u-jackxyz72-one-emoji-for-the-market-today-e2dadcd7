#!/usr/bin/env python3
"""
Competition: One Emoji for the Market Today
Selected Emoji: 🩸 (Blood Drop)
Rationale: Captures the Dec 3-5, 2026 Bitcoin crash ("bloodbath", ~29% drop from $59.7k to $42.4k,
$1.8B+ liquidations) with dark understatement—a single drop of blood for massive financial bleeding.
"""
import os
import sys

def main():
    emoji = "🩸"
    
    # Strict runtime validation: exactly one Unicode codepoint, no whitespace, no newlines
    codepoints = list(emoji)
    if len(codepoints) != 1 or not emoji or emoji.isspace() or "\n" in emoji or "\r" in emoji:
        print("Error: Entry must be exactly one emoji codepoint with no whitespace or newlines", file=sys.stderr)
        sys.exit(1)
        
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    
    # Write exact string without trailing newline
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(emoji)
        
    # Verify file content
    with open(output_path, "rb") as f:
        content = f.read()
        
    print(f"Successfully wrote emoji {emoji!r} ({content!r}) to {output_path}")

if __name__ == "__main__":
    main()
