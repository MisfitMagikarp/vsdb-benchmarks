# VectorScaleDB Quantum-Verified Benchmarks

Independent, reproducible benchmarks for VectorScaleDB — verified against quantum ground truth.

## What This Is

Every database publishes performance claims. Most are self-reported. Ours are verified by physics.

VectorScaleDB includes a built-in optimization engine. We verify its output against quantum hardware (D-Wave) to prove it finds the mathematically provable best answer. Our system gets within X% of the quantum-verified optimum.

No other database has done this.

## Benchmarks

| Benchmark | What It Measures | Method |
|-----------|-----------------|--------|
| `optimization_quality` | Internal optimizer accuracy | Our result vs quantum-verified global optimum |
| `compression_ratio` | Compression efficiency | Our ratio vs theoretical minimum |
| `safety_verification` | Safety constraint strength | Quantum-verified constraint stability |
| `cross_domain_discovery` | Cross-domain correlations | Verified inter-domain pattern detection |
| `knn_recall` | Search accuracy | Our index vs exact brute-force neighbors |
| `latency_throughput` | Raw performance | Ingest/query latency and throughput |

## Requirements

- **VectorScaleDB binary** — [Download free tier](https://vectorscaledb.com)
- **Python 3.10+**
- **D-Wave Ocean SDK** (optional, for independent quantum verification)
  ```bash
  pip install dwave-ocean-sdk
  ```

## Quick Start

```bash
# 1. Start VectorScaleDB
./vsdb

# 2. Run benchmarks
python run_benchmarks.py

# 3. (Optional) Verify against D-Wave quantum hardware
python run_benchmarks.py --quantum-verify
```

## How It Works

1. The script ingests the synthetic benchmark dataset via the REST API
2. Runs queries and measures latency, throughput, compression ratio
3. Hits the built-in quantum validation endpoint
4. If `--quantum-verify` is set: independently verifies against D-Wave quantum hardware
5. Prints a results table with all metrics

The VectorScaleDB binary is a black box. The benchmark script only uses the public REST API. D-Wave is the independent referee. Anyone can reproduce these results.

## Datasets

- `datasets/synthetic_temporal.json` — 10K temporal vectors across 5 entity types
- `datasets/synthetic_crossdomain.json` — Cross-domain pattern data
- `datasets/synthetic_compression.json` — High-redundancy data for compression testing

Generate datasets:
```bash
cd datasets && python generate_synthetic.py
```

## Independent Verification

You don't have to trust our numbers. With a free [D-Wave Leap](https://cloud.dwavesys.com/leap/) account:

```bash
python run_benchmarks.py --quantum-verify --dwave-token YOUR_TOKEN
```

The script retrieves the optimization result from VectorScaleDB, then independently submits the same problem to D-Wave's quantum hardware. If our number matches D-Wave's number, the benchmark is quantum-verified.

## License

MIT — use these benchmarks however you want.

## Results

See [vectorscaledb.com/benchmarks](https://vectorscaledb.com/benchmarks) for the latest numbers.
