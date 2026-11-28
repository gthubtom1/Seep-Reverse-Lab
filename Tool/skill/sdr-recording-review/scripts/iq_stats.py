#!/usr/bin/env python3
"""Read cf32le IQ only. No radio access, FFT, demodulation or target execution."""
import argparse
import hashlib
import json
import math
import struct
import sys
from pathlib import Path


def iq_stats(path, sample_rate=None):
    if sample_rate is not None and (not math.isfinite(sample_rate) or sample_rate <= 0):
        raise ValueError("sample rate must be finite and positive")
    count = 0
    sum_i = sum_q = sum_power = peak_power = 0.0
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        while True:
            block = stream.read(8 * 65536)
            if not block:
                break
            if len(block) % 8:
                raise ValueError("truncated complex sample")
            digest.update(block)
            for i, q in struct.iter_unpack("<ff", block):
                if not (math.isfinite(i) and math.isfinite(q)):
                    raise ValueError(f"nonfinite sample at index {count}")
                power = i * i + q * q
                sum_i += i
                sum_q += q
                sum_power += power
                peak_power = max(peak_power, power)
                count += 1
    if not count:
        raise ValueError("empty recording")
    return {"format": "cf32le", "sha256": digest.hexdigest(), "samples": count,
            "mean_i": sum_i / count, "mean_q": sum_q / count,
            "mean_power": sum_power / count, "peak_magnitude": math.sqrt(peak_power),
            "sample_rate": sample_rate,
            "duration_seconds": count / sample_rate if sample_rate else None,
            "limitations": "No demodulation; float full-scale and clipping unknown"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--sample-rate", type=float)
    args = parser.parse_args()
    try:
        print(json.dumps(iq_stats(args.file, args.sample_rate), indent=2, allow_nan=False))
        return 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
