def _truncate(text: str, width: int) -> str:
    return text if len(text) <= width else text[: max(0, width - 3)] + "..."


def print_table(
    rows: list[dict[str, str]],
    max_rows: int | None = None,
    max_cols: int | None = None,
    max_col_width: int = 18,
) -> None:
    """Print rows in a clean table format.

    By default prints all rows and all columns. Pass `max_rows` and/or
    `max_cols` to limit how many rows or columns are displayed.
    """
    if not rows:
        print("(empty dataset)")
        return

    preview = rows if max_rows is None else rows[:max_rows]
    all_columns = list(preview[0].keys())
    ellipsis_col = "..."

    if max_cols is not None and max_cols < len(all_columns):
        display_cols = all_columns[:max_cols] + [ellipsis_col]
    else:
        display_cols = all_columns

    widths = {
        col: (
            len(ellipsis_col)
            if col == ellipsis_col
            else min(
                max_col_width,
                max(len(col), *(len(str(row.get(col, ""))) for row in preview)),
            )
        )
        for col in display_cols
    }

    def fmt_row(values: dict[str, str]) -> str:
        return " | ".join(
            ellipsis_col
            if c == ellipsis_col
            else _truncate(str(values.get(c, "")), widths[c]).ljust(widths[c])
            for c in display_cols
        )

    header = " | ".join(c.ljust(widths[c]) for c in display_cols)
    separator = "-+-".join("-" * widths[c] for c in display_cols)

    print(header)
    print(separator)
    for row in preview:
        print(fmt_row(row))
    print(f"\n[{len(preview)} rows x {len(all_columns)} columns]")
