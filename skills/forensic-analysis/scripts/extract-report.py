#!/usr/bin/env python3
"""Extract a report from an agent transcript when the agent couldn't write it directly.

Usage: extract-report.py <transcript-path> <output-path>

Parses the JSONL transcript, finds Write tool calls, and extracts the content
from the last successful Write attempt.
"""

import json
import sys


def extract(transcript_path: str, output_path: str) -> bool:
    content = None
    with open(transcript_path) as f:
        for line in f:
            try:
                obj = json.loads(line)
                if obj.get("type") != "assistant":
                    continue
                msg = obj.get("message", {})
                for block in msg.get("content", []):
                    if not isinstance(block, dict):
                        continue
                    if block.get("type") == "tool_use" and block.get("name") == "Write":
                        c = block.get("input", {}).get("content")
                        if c:
                            content = c
            except (json.JSONDecodeError, KeyError):
                continue

    if content:
        with open(output_path, "w") as out:
            out.write(content)
        return True
    return False


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <transcript-path> <output-path>", file=sys.stderr)
        sys.exit(1)

    if extract(sys.argv[1], sys.argv[2]):
        print(f"Extracted report to {sys.argv[2]}")
    else:
        print("No Write tool call with content found in transcript", file=sys.stderr)
        sys.exit(1)
