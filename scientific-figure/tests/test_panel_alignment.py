from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))

from audit_panel_alignment import require_matplotlib_panel_alignment


def test_equal_row_panels_pass_alignment_gate(tmp_path):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(4, 2))
    report = require_matplotlib_panel_alignment(
        fig,
        axes=list(axes),
        panel_ids=["a", "b"],
        row_groups=[["a", "b"]],
        json_out=tmp_path / "alignment.json",
    )
    assert report["verdict"] == "PASS"
    assert (tmp_path / "alignment.json").is_file()
    plt.close(fig)
