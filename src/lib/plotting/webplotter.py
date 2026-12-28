import pandas as pd
import plotly.express as px

from ..environment.context import APP_DIR, EXPORT_DIR

WEBPAGE_EXPORT_DIR = APP_DIR / "webpage" / EXPORT_DIR.name

WEBPAGE_GRAPHS_DIR = WEBPAGE_EXPORT_DIR / "graphs"
WEBPAGE_INDEX_PATH = WEBPAGE_EXPORT_DIR / "index.html"

WEBPAGE_GRAPHS_DIR.mkdir(parents=True, exist_ok=True)

html_links = []


def generate_website():
    for csv_file in EXPORT_DIR.glob("*.csv"):
        df = pd.read_csv(csv_file)
        df = df.set_index(["SampledDate"])

        # Try to guess what to plot — adjust as needed
        numeric_cols = df.select_dtypes(include="number").columns
        if len(numeric_cols) < 2:
            print(f"Skipping {csv_file.name} — not enough numeric columns")
            continue

        fig = px.line(df, x=df.index, y=numeric_cols[1:], title=csv_file.stem)
        html_filename = csv_file.stem + ".html"
        html_path = WEBPAGE_GRAPHS_DIR / html_filename

        fig.write_html(html_path, full_html=True, include_plotlyjs="cdn")

        # For the index.html
        display_name = csv_file.stem.replace("_", " ").title()
        html_links.append(
            f'<li><a href="graphs/{html_filename}" target="_blank">{display_name}</a></li>'
        )

    html_links_string = "\n    ".join(html_links)

    # Write the index.html
    index_html = f"""<!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <title>Graph Viewer</title>
      <link rel="stylesheet" href="styles.css">
    </head>
    <body>
      <h1>Graphs</h1>
      <ul>
        {html_links_string}
      </ul>
    </body>
    </html>
    """

    WEBPAGE_INDEX_PATH.write_text(index_html)
    print(f"Done generating plots and index.html to {WEBPAGE_EXPORT_DIR}")


if __name__ == "__main__":
    generate_website()
