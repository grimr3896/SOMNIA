"""Runtime-specific checkpoint smoke tests for SOMNIA.

Run only with trusted local checkpoint files. Python pickle is unsafe for
untrusted input. This script is a proposed experiment harness and has not yet
been executed in the project environment.
"""
from __future__ import annotations

import pickle
import random
import tempfile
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


def mesa_round_trip() -> None:
    baseline = CounterModel(seed=1701)
    for _ in range(20):
        baseline.step()
    expected = (baseline.counter.total, baseline.rng.getstate())

    trial = CounterModel(seed=1701)
    for _ in range(7):
        trial.step()

    with tempfile.TemporaryDirectory() as tmp:
        checkpoint = Path(tmp) / "mesa-checkpoint.pkl"
        checkpoint.write_bytes(pickle.dumps(trial, protocol=pickle.HIGHEST_PROTOCOL))
        restored = pickle.loads(checkpoint.read_bytes())

    for _ in range(13):
        restored.step()
    actual = (restored.counter.total, restored.rng.getstate())
    assert actual == expected, "Mesa checkpoint continuation diverged"
    print("PASS Mesa: checkpoint/restore continuation matches uninterrupted run")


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


def serializable_simpy_round_trip() -> None:
    baseline_env = Environment()
    baseline_clock = SerializableClock(baseline_env)
    baseline_env.process(baseline_clock)
    baseline_env.run(until=20)
    expected = list(baseline_clock.ticks)

    trial_env = Environment()
    trial_clock = SerializableClock(trial_env)
    trial_env.process(trial_clock)
    trial_env.run(until=7)

    with tempfile.TemporaryDirectory() as tmp:
        checkpoint = Path(tmp) / "serializable-simpy-checkpoint.pkl"
        checkpoint.write_bytes(
            pickle.dumps((trial_env, trial_clock), protocol=pickle.HIGHEST_PROTOCOL)
        )
        restored_env, restored_clock = pickle.loads(checkpoint.read_bytes())

    restored_env.run(until=20)
    assert restored_clock.ticks == expected, (
        "SerializableSimpy checkpoint continuation diverged"
    )
    print(
        "PASS SerializableSimpy: checkpoint/restore continuation "
        "matches uninterrupted run"
    )


if __name__ == "__main__":
    mesa_round_trip()
    serializable_simpy_round_trip()
    print("Both runtime-specific smoke tests passed.")
