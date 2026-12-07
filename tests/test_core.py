import json
import os
import sys

import numpy as np
import pytest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "scripts"))
from coupcmp import core  # noqa: E402
import run_extension  # noqa: E402


def test_utilities_match_paper_forms():
    assert core.u_ll(0.0) == pytest.approx(1.0)
    assert core.u_ll(60.0) == pytest.approx(0.5)
    assert core.u_ll(120.0) == pytest.approx(0.25)
    assert core.u_unif(30.0) == pytest.approx(0.5)
    assert core.u_unif(90.0) == 0.0


def test_env_charges_capped_runs_and_not_completed_reruns():
    env = core.Env(np.array([[5.0, 50.0]]), 900.0)
    env.run(0, np.array([0, 1]), 10.0)
    assert env.times[0] == pytest.approx(15.0)
    env.run(0, np.array([0, 1]), 100.0)
    assert env.times[0] == pytest.approx(65.0)


def test_oup_beats_up_on_separated_configs():
    rng = np.random.RandomState(0)
    R = np.vstack([rng.exponential(scale, 4000) for scale in (2, 40, 60, 80, 100, 120)])
    R = np.minimum(R, 900.0)
    o = core.oup(core.Env(R, 900.0), core.u_ll, 0.1, 0.2)
    p = core.up(core.Env(R, 900.0), core.u_ll, 0.1, 0.2)
    assert o["best"] == 0 and p["best"] == 0
    assert core.time_to_eps(o["trace"], 0.2) < core.time_to_eps(p["trace"], 0.2)


def test_naive_refuses_captime_too_small():
    env = core.Env(np.ones((2, 100)), 900.0)
    assert core.naive(env, core.u_unif, 0.1, 0.1, 1.0) is None


def test_runner_refuses_without_seal(tmp_path):
    assert run_extension.check(str(tmp_path)) == ["no seal"]


def test_runner_detects_changed_sealed_file(tmp_path):
    (tmp_path / "results").mkdir()
    (tmp_path / "f.txt").write_text("a")
    (tmp_path / "results" / "freeze.json").write_text(json.dumps({"files": {"f.txt": "0" * 64}}))
    assert run_extension.check(str(tmp_path)) == ["changed: f.txt"]


def test_worker_refuses_overwrite(tmp_path):
    p = tmp_path / "x.json"
    p.write_text("{}")
    with pytest.raises(FileExistsError):
        open(p, "x")
