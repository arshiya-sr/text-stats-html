from pathlib import Path


def write_html_report(stats, top, output_path):
    if not isinstance(output_path, str):
        raise TypeError("The file output_path should be a str")
    elif not output_path.strip():
        raise ValueError("The file output_path shouldn't be an empty string")

    file_output_path = Path(output_path)

    rows = stats.word_counter.most_common(top)
    unpacked_rows = []
    for index, (row_head, row_data) in enumerate(rows):
        unpacked_rows.append(
            f'<tr class="table-row"><th class="table-head">{index + 1}. {row_head}:</th><td class="table-data">{row_data} times</td></tr>')

    lines_count = stats.lines_count
    rows_code = "\n\t\t\t\t\t".join(unpacked_rows)
    html_text = f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Text stat</title>
    <link rel="stylesheet" href="../css/reset.css">
    <link rel="stylesheet" href="../css/base.css">
    <link rel="stylesheet" href="../css/components.css">
</head>

<body>
    <header class="header">
        <h1 class="title">Text stat reporter</h1>
    </header>
    <main class="main">
        <section class="lines-count-section">
            <div class="container">
                <p class="lines-count">{lines_count} Lines</p>
            </div>
        </section>
        <section class="top-words-section">
            <div class="container">
                <table class="top-words-table">
                    {rows_code}
                </table>
            </div>

        </section>
    </main>
</body>

</html>"""
    file_output_path.parent.mkdir(parents=True, exist_ok=True)
    with file_output_path.open(encoding="utf-8", mode='w') as file:
        file.write(html_text)
