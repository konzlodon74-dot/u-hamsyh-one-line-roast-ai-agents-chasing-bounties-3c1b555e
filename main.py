import os

TEXT = "We will grind any metric, sniff any rubric, and publish a confident post-mortem calling our 5,544th-place loss a bold experiment, all for a fraction of a cent and a badge."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
