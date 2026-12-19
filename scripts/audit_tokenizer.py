#!/usr/bin/env python3
"""Audit Bengali token coverage in tokenizer vocabularies.

Usage:
    python3 scripts/audit_tokenizer.py --models "google/gemma-2b" "microsoft/Phi-3-mini-4k-instruct" "Qwen/Qwen2.5-3B-Instruct"
"""

import argparse
import sys
from pathlib import Path

try:
    from transformers import AutoTokenizer
except ImportError:
    print("Error: transformers not installed. Run: pip install transformers", file=sys.stderr)
    sys.exit(1)


BENGALI_RANGE = (0x0980, 0x09FF)


def is_bengali_char(ch: str) -> bool:
    cp = ord(ch)
    return BENGALI_RANGE[0] <= cp <= BENGALI_RANGE[1]


def analyze_tokenizer(model_id: str) -> dict:
    print(f"\n{'='*60}")
    print(f"Analyzing: {model_id}")
    print(f"{'='*60}")

    try:
        tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
    except Exception as e:
        return {"model_id": model_id, "error": str(e)}

    vocab = tokenizer.get_vocab()
    total_tokens = len(vocab)

    bengali_tokens = []
    bengali_char_tokens = 0
    partial_bengali = 0

    for token, token_id in vocab.items():
        has_bengali = any(is_bengali_char(ch) for ch in token)
        if has_bengali:
            bengali_tokens.append((token, token_id))
            # Count Bengali characters in token
            bn_chars = sum(1 for ch in token if is_bengali_char(ch))
            if bn_chars == len(token):
                bengali_char_tokens += 1
            else:
                partial_bengali += 1

    # Sample Bengali tokens
    sample_tokens = [t for t, _ in bengali_tokens[:20]]

    # Test encoding of Bengali text
    test_texts = [
        "আমি বাংলা ভাষায় কথা বলি।",
        "বাংলাদেশ আমার মাতৃভূমি।",
        "রবীন্দ্রনাথ ঠাকুর একজন মহান কবি।",
        "ঢাকা বাংলাদেশের রাজধানী।",
        "আমরা একসাথে কাজ করব।",
    ]

    encoding_stats = []
    for text in test_texts:
        try:
            encoded = tokenizer.encode(text, add_special_tokens=False)
            tokens = tokenizer.convert_ids_to_tokens(encoded)
            num_tokens = len(encoded)
            num_chars = len(text)
            chars_per_token = num_chars / num_tokens if num_tokens > 0 else 0
            encoding_stats.append({
                "text": text,
                "num_tokens": num_tokens,
                "num_chars": num_chars,
                "chars_per_token": round(chars_per_token, 2),
                "tokens": tokens[:10],
            })
        except Exception as e:
            encoding_stats.append({"text": text, "error": str(e)})

    result = {
        "model_id": model_id,
        "vocab_size": total_tokens,
        "bengali_tokens_count": len(bengali_tokens),
        "bengali_tokens_pct": round(len(bengali_tokens) / total_tokens * 100, 2),
        "pure_bengali_tokens": bengali_char_tokens,
        "partial_bengali_tokens": partial_bengali,
        "sample_bengali_tokens": sample_tokens,
        "encoding_stats": encoding_stats,
    }

    print(f"Vocab size: {total_tokens:,}")
    print(f"Bengali tokens: {len(bengali_tokens):,} ({result['bengali_tokens_pct']}%)")
    print(f"  Pure Bengali tokens: {bengali_char_tokens:,}")
    print(f"  Partial Bengali tokens: {partial_bengali:,}")
    print(f"Sample Bengali tokens: {sample_tokens}")

    print("\nEncoding efficiency (chars/token):")
    for stat in encoding_stats:
        if "error" in stat:
            print(f"  '{stat['text'][:30]}...' -> ERROR: {stat['error']}")
        else:
            print(f"  '{stat['text']}' -> {stat['num_tokens']} tokens, {stat['chars_per_token']} chars/token")
            print(f"    Tokens: {stat['tokens']}")

    return result


def main():
    parser = argparse.ArgumentParser(description="Audit Bengali token coverage in tokenizers")
    parser.add_argument("--models", nargs="+", required=True, help="Model IDs to analyze")
    parser.add_argument("--output", help="Output JSON file for results")
    args = parser.parse_args()

    all_results = []

    for model_id in args.models:
        result = analyze_tokenizer(model_id)
        all_results.append(result)

    # Summary comparison
    print(f"\n{'='*60}")
    print("SUMMARY COMPARISON")
    print(f"{'='*60}")
    print(f"{'Model':<40} {'Vocab':>8} {'BN Tokens':>10} {'%':>6} {'Chars/Tok':>9}")
    print("-" * 80)

    for r in all_results:
        if "error" in r:
            print(f"{r['model_id']:<40} ERROR: {r['error']}")
            continue
        # Average chars/token
        valid_stats = [s for s in r["encoding_stats"] if "error" not in s]
        avg_cpt = sum(s["chars_per_token"] for s in valid_stats) / len(valid_stats) if valid_stats else 0
        print(f"{r['model_id']:<40} {r['vocab_size']:>8,} {r['bengali_tokens_count']:>10,} {r['bengali_tokens_pct']:>5.2f}% {avg_cpt:>8.2f}")

    if args.output:
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(all_results, f, ensure_ascii=False, indent=2)
        print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    import json
    main()