import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    from pathlib import Path

    import polars as pl

    return Path, pl


@app.cell
def _(pl):
    observations = pl.DataFrame({"group": ["A", "B", "A"], "value": [1, 2, 3]})
    summary = observations.group_by("group").mean().sort("group")
    summary  # noqa: B018 - display the table in marimo
    return (summary,)


@app.cell
def _(Path, summary):
    Path("outputs").mkdir(exist_ok=True)
    summary.write_csv("outputs/summary.csv")
    return


if __name__ == "__main__":
    app.run()
