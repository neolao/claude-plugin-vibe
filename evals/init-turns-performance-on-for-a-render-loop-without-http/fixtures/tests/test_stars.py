import random

from starfield import advance, project, spawn


def test_spawns_the_requested_number_of_stars():
    assert len(spawn(5, random.Random(1))) == 5


def test_moves_stars_towards_the_viewer():
    assert advance([(0.0, 0.0, 0.5)], 0.1)[0][2] == 0.4


def test_respawns_a_star_that_passed_the_viewer():
    assert advance([(0.0, 0.0, 0.05)], 0.1, random.Random(1))[0][2] == 1.0


def test_projects_the_centre_star_to_the_middle_cell():
    assert project((0.0, 0.0, 1.0), 80, 24) == (40, 12)
