import numpy as np
from ref_toolkit.sim.neuromorphic_diagram import compute_critical_g_rel


def test_neuromorphic_simulation():
    # Use a small grid for speed in testing
    alpha_grid = np.linspace(0.0, 1.0, 5)
    alpha, gcrit = compute_critical_g_rel(alpha_grid)

    assert len(alpha) == 5
    assert len(gcrit) == 5

    # Check that g_crit values are within the search range [0.5, 1.5]
    assert np.all(gcrit >= 0.5)
    assert np.all(gcrit <= 1.5)

    # Check that it's not just returning the default high value everywhere
    # My verification showed values changing.
    assert np.std(gcrit) > 0.0 or gcrit[0] != 1.5
