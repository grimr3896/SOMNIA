"""Repeated checkpoint/restore microbenchmarks for the SOMNIA research lab.

This is an experiment harness, not SOMNIA runtime/product code. It compares
uninterrupted execution with runtime-native pickle checkpoint/restore for
fixed workloads. Run only trusted checkpoint payloads.
"""
from __future__ import annotations

import argparse
import csv
import pickle
import random
import statistics
import time
from pathlib import Path

from mesa import Agent, Model
from SerializableSimpy.core import Environment, Process


class CounterAgent(Agent):
    def __init__(self, model: "CounterModel") -> None:
        super().__init__(model)
        self.total = 0

    def step(self) -> None:
        self.total += self.model.rng.randint(1, 9)


class CounterModel(Model):
    def __init__(self, seed: int) -> None:
        super().__init__(seed=seed)
        self.rng = random.Random(seed)
        self.counter = CounterAgent(self)

    def step(self) -> None:
        self.counter.step()


class SerializableClock(Process):
    def __init__(self, env: Environment) -> None:
        self.env = env
        self.ticks: list[float] = []

    def on_initialize(self, env: Environment) -> None:
        self.env = env
        self.on_tick()

    def on_tick(self) -> None:
        self.ticks.append(self.env.get_now())
        self.env.timeout(1, self.on_tick, tuple())


def timed(fn):
    start = time.perf_counter_ns()
    value = fn()
    return value, (time.perf_counter_ns() - start) / 1_000_000


def mesa_baseline(steps: int, seed: int):
    model = CounterModel(seed)
    for _ in range(steps):
        model.step()
    return model.counter.total, model.rng.getstate()


def mesa_checkpoint(steps: int, split: int, seed: int):
    model = CounterModel(seed)
    for _ in range(split):
        model.step()
    payload = pickle.dumps(model, protocol=pickle.HIGHEST_PROTOCOL)
    restored = pickle.loads(payload)
    for _ in range(steps - split):
        restored.step()
    return (restored.counter.total, restored.rng.getstate()), len(payload)


def simpy_baseline(end_time: int):
    env = Environment()
    clock = SerializableClock(env)
    env.process(clock)
    env.run(until=end_time)
    return tuple(clock.ticks)


def simpy_checkpoint(end_time: int, split: int):
    env = Environment()
    clock = SerializableClock(env)
    env.process(clock)
    env.run(until=split)
    payload = pickle.dumps((env, clock), protocol=pickle.HIGHEST_PROTOCOL)
    restored_env, restored_clock = pickle.loads(payload)
    restored_env.run(until=end_time)
    return tuple(restored_clock.ticks), len(payload)


def record_runtime(name, baseline_fn, checkpoint_fn, trials, warmups, output):
    # Warm up interpreter/import caches; warmups are not included in raw data.
    for i in range(warmups):
        baseline_fn()
        checkpoint_fn()

    rows = []
    for trial in range(1, trials + 1):
        expected, baseline_ms = timed(baseline_fn)
        (actual, payload_bytes), checkpoint_ms = timed(checkpoint_fn)
        if actual != expected:
            raise AssertionError(f"{name} trial {trial}: restored result differs from baseline")
        rows.append({
            "runtime": name,
            "trial": trial,
            "baseline_ms": f"{baseline_ms:.6f}",
            "checkpoint_path_ms": f"{checkpoint_ms:.6f}",
            "overhead_ms": f"{checkpoint_ms - baseline_ms:.6f}",
            "checkpoint_bytes": payload_bytes,
            "result_match": True,
        })

    with output.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        if output.stat().st_size == 0:
            writer.writeheader()
        writer.writerows(rows)

    base = [float(r["baseline_ms"]) for r in rows]
    ckpt = [float(r["checkpoint_path_ms"]) for r in rows]
    sizes = [int(r["checkpoint_bytes"]) for r in rows]
    print(
        f"BENCH {name}: n={trials}; "
        f"baseline median={statistics.median(base):.4f} ms; "
        f"checkpoint-path median={statistics.median(ckpt):.4f} ms; "
        f"checkpoint median size={statistics.median(sizes):.0f} bytes; "
        f"all {trials} result comparisons passed"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--trials", type=int, default=30)
    parser.add_argument("--warmups", type=int, default=5)
    parser.add_argument("--steps", type=int, default=2000)
    parser.add_argument("--split", type=int, default=700)
    parser.add_argument("--simpy-end", type=int, default=2000)
    parser.add_argument("--simpy-split", type=int, default=700)
    parser.add_argument("--output", type=Path, default=Path("benchmark-results.csv"))
    args = parser.parse_args()
    if args.trials < 30:
        raise SystemExit("--trials must be >= 30 for this preregistered exploratory run")
    if not (0 < args.split < args.steps):
        raise SystemExit("Require 0 < --split < --steps")
    if not (0 < args.simpy_split < args.simpy_end):
        raise SystemExit("Require 0 < --simpy-split < --simpy-end")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("", encoding="utf-8")

    record_runtime(
        "Mesa-3.5.4",
        lambda: mesa_baseline(args.steps, seed=1701),
        lambda: mesa_checkpoint(args.steps, args.split, seed=1701),
        args.trials, args.warmups, args.output,
    )
    record_runtime(
        "SerializableSimpy-0.0.3",
        lambda: simpy_baseline(args.simpy_end),
        lambda: simpy_checkpoint(args.simpy_end, args.simpy_split),
        args.trials, args.warmups, args.output,
    )
    print(f"Raw trial data: {args.output}")


if __name__ == "__main__":
    main()
