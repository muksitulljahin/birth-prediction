def _truncate(text: str, width: int) -> str:
    return text if len(text) <= width else text[: max(0, width - 3)] + "..."


def _resolve_count(value: bool | int | None, default_n: int) -> int:
    if value is None or value is False:
        return 0
    if value is True:
        return default_n
    return max(0, int(value))


def _select_indices(
    total: int,
    start: bool | int | None,
    mid: bool | int | None,
    end: bool | int | None,
    default_n: int,
) -> list[int | None]:
    """Return selected indices with None marking skipped '...' gaps.

    When start, mid, and end are all False/None, returns all indices.
    """
    s = _resolve_count(start, default_n)
    m = _resolve_count(mid, default_n)
    e = _resolve_count(end, default_n)

    if s == 0 and m == 0 and e == 0:
        return list(range(total))

    groups: list[list[int]] = []
    if s > 0:
        groups.append(list(range(0, min(s, total))))
    if m > 0:
        mid_start = max(0, (total - m) // 2)
        groups.append(list(range(mid_start, min(mid_start + m, total))))
    if e > 0:
        groups.append(list(range(max(0, total - e), total)))

    result: list[int | None] = []
    last_idx = -1
    for group in groups:
        for idx in group:
            if idx <= last_idx:
                continue
            if last_idx != -1 and idx > last_idx + 1:
                result.append(None)
            result.append(idx)
            last_idx = idx
    return result


def print_table(
    rows: list[dict[str, str]],
    *,
    start_rows: bool | int | None = None,
    mid_rows: bool | int | None = None,
    end_rows: bool | int | None = None,
    start_cols: bool | int | None = None,
    mid_cols: bool | int | None = None,
    end_cols: bool | int | None = None,
    max_col_width: int = 18,
) -> None:
    """Print rows in a clean table format.

    By default prints all rows and all columns. Use `start_*`, `mid_*`, and
    `end_*` with `True` (default count: 3 rows / 2 cols), `False`/`None`, or
    an exact integer count to pick slices.
    """
    if not rows:
        print("(empty dataset)")
        return

    all_columns = list(rows[0].keys())
    ellipsis = "..."

    row_indices = _select_indices(len(rows), start_rows, mid_rows, end_rows, default_n=3)
    col_indices = _select_indices(len(all_columns), start_cols, mid_cols, end_cols, default_n=2)

    display_cols: list[str] = [
        ellipsis if i is None else all_columns[i] for i in col_indices
    ]
    real_rows = [rows[i] for i in row_indices if i is not None]

    widths = {
        col: (
            len(ellipsis)
            if col == ellipsis
            else min(
                max_col_width,
                max(len(col), *(len(str(row.get(col, ""))) for row in real_rows)),
            )
        )
        for col in display_cols
    }

    header = " | ".join(c.ljust(widths[c]) for c in display_cols)
    separator = "----".join("-" * widths[c] for c in display_cols)

    print(header)
    print(separator)
    for ri in row_indices:
        if ri is None:
            print(" | ".join(ellipsis.ljust(widths[c]) for c in display_cols))
        else:
            row = rows[ri]
            print(
                " | ".join(
                    ellipsis.ljust(widths[c])
                    if c == ellipsis
                    else _truncate(str(row.get(c, "")), widths[c]).ljust(widths[c])
                    for c in display_cols
                )
            )
    print(f"\n[{len(real_rows)} of {len(rows)} rows x {len(all_columns)} columns]")
