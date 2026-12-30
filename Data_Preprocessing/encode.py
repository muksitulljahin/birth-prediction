from copy import deepcopy


def _is_numeric(value: str) -> bool:
    try:
        float(value)
        return True
    except ValueError:
        return False


def find_categorical_columns(rows: list[dict[str, str]]) -> list[str]:
    """Automatically detect columns containing non-numeric (text) values."""
    if not rows:
        return []

    columns = list(rows[0].keys())
    cat_cols: list[str] = []
    for col in columns:
        for row in rows:
            val = str(row.get(col, "")).strip()
            if val and not _is_numeric(val):
                cat_cols.append(col)
                break
    return cat_cols


def build_label_map(rows: list[dict[str, str]], column: str) -> dict[str, int]:
    """Build a sorted label-to-integer map for a categorical column."""
    unique_values = sorted(
        {str(r.get(column, "")).strip() for r in rows if str(r.get(column, "")).strip()}
    )
    return {val: idx for idx, val in enumerate(unique_values)}


def encode_data(
    rows: list[dict[str, str]],
    ignore_columns: list[str] | set[str] | None = None,
    maps: dict[str, dict[str, int]] | None = None,
    *,
    return_maps: bool = False,
) -> list[dict[str, str]] | tuple[list[dict[str, str]], dict[str, dict[str, int]]]:
    """Automatically encode all non-numeric columns.

    Pass `ignore_columns` to skip specific columns and leave them untouched.
    Returns encoded_rows by default, or (encoded_rows, label_maps) when
    `return_maps=True`.
    """
    if not rows:
        return ([], {}) if return_maps else []

    ignored = set(ignore_columns or [])
    target_cols = [col for col in find_categorical_columns(rows) if col not in ignored]
    label_maps = (
        {col: col_map for col, col_map in maps.items() if col not in ignored}
        if maps is not None
        else {col: build_label_map(rows, col) for col in target_cols}
    )

    encoded_rows = deepcopy(rows)
    for row in encoded_rows:
        for col, col_map in label_maps.items():
            if col not in row:
                continue
            cleaned = str(row[col]).strip()
            row[col] = str(col_map[cleaned]) if cleaned in col_map else ""

    return (encoded_rows, label_maps) if return_maps else encoded_rows
