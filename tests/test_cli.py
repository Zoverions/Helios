from click.testing import CliRunner
from ref_toolkit.cli import fpe_main, sim_main


def test_cli_fpe_demo():
    runner = CliRunner()
    res = runner.invoke(fpe_main, ['--mode', 'demo', '--out', 'test_out.png'])
    assert res.exit_code == 0
    assert 'FPE analysis complete' in res.output


def test_cli_fpe_custom_params():
    runner = CliRunner()
    res = runner.invoke(fpe_main, ['--mode', 'uniform', '--omega', '1.2', '--g_rel', '0.1', '--out', 'test_out_custom.png'])
    assert res.exit_code == 0
    assert 'FPE analysis complete' in res.output


def test_cli_sim():
    runner = CliRunner()
    res = runner.invoke(sim_main, ['--chip', 'test-chip', '--out', 'test_phase.json'])
    assert res.exit_code == 0
    assert 'Neuromorphic simulation complete' in res.output