import datetime as dt
import re
import pandas as pd


def export_figure(fig, folder, filename, dpi=300, **kwargs):
    """
    Export a figure to a file.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to export.
    folder : str
        The path to the folder where the figure will be saved.
    filename : str
        The name of the file where the figure will be saved.
    dpi : int, optional
        The resolution of the saved figure in dots per inch. Default is 300.
    **kwargs : dict
        Additional keyword arguments passed to
        `matplotlib.figure.Figure.savefig`.

    Returns
    -------
    None
    """
    filename = (f"{filename}_"
                f"{dt.datetime.now().strftime(r'%Y-%m-%d_%H-%M-%S')}.png"
                )
    fig.savefig(f"{folder}/{filename}", dpi=dpi, **kwargs)


def split_label(label):
    """
    Split a label into a list of words.
    """
    match = re.match(r"^(.*?)\s*\((.*?)\)\s*$", label)

    if match:
        return match.group(1), match.group(2)

    return label, ""


def export_figure_data(fig, filename, folder='test_outputs'):
    """
    Export the figure data to a specified folder with a given filename.
    """
    data = []
    metadata = []

    for i, ax in enumerate(fig.axes):

        axis_id = f"Axis {i+1}"

        xlabel, xunit = split_label(ax.get_xlabel())
        ylabel, yunit = split_label(ax.get_ylabel())

        metadata.append({
            "axis": axis_id,
            "title": ax.get_title(),
            "ylabel": ylabel,
            "yunit": yunit,
            "xlabel": xlabel,
            "xunit": xunit,
        })

        for j, line in enumerate(ax.get_lines()):

            label = line.get_label()

            if label.startswith("_"):
                label = f"Line {j + 1}"

            for x, y in zip(line.get_xdata(), line.get_ydata()):
                data.append({
                    "Axis": axis_id,
                    "Label": label,
                    "X": x,
                    "Y": y,
                })

    df = pd.DataFrame(data, columns=["Axis", "Label", "X", "Y"])

    with open(f"{folder}/{filename}"
              f"_{dt.datetime.now().strftime(r'%Y-%m-%d_%H-%M-%S')}"
              f".txt",
              "w", encoding="utf-8", newline="") as f:

        if fig._suptitle is not None:
            f.write(f"# Figure title: {fig._suptitle.get_text()}\n")

        for ax in metadata:
            f.write(f"# {ax['axis']}: {ax['title']}\n")
            f.write(f"#   X: {ax['xlabel']}, Units: {ax['xunit']}\n")
            f.write(f"#   Y: {ax['ylabel']}, Units: {ax['yunit']}\n")
        f.write("\n")

        df.to_csv(f, sep="\t", index=False)


def export(fig, folder, filename, dpi=300, **kwargs):
    """
    Export a figure and its data to files.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to export.
    folder : str
        The path to the folder where the figure and data will be saved.
    filename : str
        The base name of the files where the figure and data will be saved.
    dpi : int, optional
        The resolution of the saved figure in dots per inch. Default is 300.
    **kwargs : dict
        Additional keyword arguments passed to
        `matplotlib.figure.Figure.savefig`.

    Returns
    -------
    None
    """
    export_figure(fig, folder, filename, dpi=dpi, **kwargs)
    export_figure_data(fig, filename=f"{filename}_data", folder=folder)