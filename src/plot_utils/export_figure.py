import datetime as dt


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
