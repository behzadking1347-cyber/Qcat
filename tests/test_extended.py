import math

import numpy as np
import pandas as pd
import pytest

from qcat import (
    Entity,
    angle_between,
    clean_numeric,
    dot,
    group_summary,
    move_towards,
    normalize_columns,
    polygon_points,
    rotate,
    save_json,
)


def test_vector_helpers():
    assert dot((1, 2), (3, 4)) == 11
    assert math.isclose(angle_between((1, 0), (0, 1)), math.pi / 2)
    assert np.allclose(rotate((1, 0), math.pi / 2), (0, 1))
    assert np.allclose(move_towards((0, 0), (3, 4), 2), (1.2, 1.6))


def test_data_transformations(tmp_path):
    frame = pd.DataFrame({"group": ["a", "a", "b"], "score": ["10", "20", "30"]})
    cleaned = clean_numeric(frame, ["score"])
    assert cleaned["score"].tolist() == [10, 20, 30]
    assert normalize_columns(cleaned, ["score"])["score"].tolist() == [0.0, 0.5, 1.0]
    assert group_summary(cleaned, "group", "score")["score_mean"].tolist() == [15.0, 30.0]
    path = save_json(cleaned, tmp_path / "scores.json")
    assert path.exists()


def test_turtle_geometry():
    points = polygon_points(4, 10)
    assert len(points) == 4
    assert points[0] == (10.0, 0.0)
    with pytest.raises(ValueError):
        polygon_points(2, 10)


def test_entity_helpers():
    entity = Entity(0, 0, 10, 10, speed=10)
    assert entity.center == (5, 5)
    entity.set_velocity_towards((25, 5))
    entity.update(1)
    assert entity.x == 10
    entity.keep_inside((0, 0, 15, 15))
    assert entity.x == 5
