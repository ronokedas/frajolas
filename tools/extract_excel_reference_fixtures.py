from __future__ import annotations

import json
from datetime import date, datetime, time
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

SOURCE = Path(r"C:\temp\planilha_frajola.xlsx")
OUTPUT = Path(r"C:\frajola-quant-desk\tests\fixtures\excel_reference_values.json")

CASES = {
    "Paridade e Variação PTAX": {
        "inputs": ["F3", "F4", "F5", "F6", "F7", "F9", "F10", "I3", "I5", "I7", "I9"],
        "range": "A1:L24",
    },
    "Extremo": {"inputs": ["B2", "C2"], "range": "A1:C6"},
    "Vtc": {"inputs": ["E5", "E6", "E9", "E12", "E13"], "range": "A1:E21"},
}


def json_value(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, (datetime, date, time)):
        return value.isoformat()
    return str(value)


def main() -> None:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"Planilha não encontrada: {SOURCE}")
    formulas = load_workbook(SOURCE, data_only=False, read_only=False)
    values = load_workbook(SOURCE, data_only=True, read_only=False)

    result: dict[str, Any] = {
        "source": str(SOURCE),
        "note": "Historical Excel cache fixture; not live market data.",
        "worksheets": {},
    }
    total = 0
    for sheet_name, config in CASES.items():
        ws = formulas[sheet_name]
        value_ws = values[sheet_name]
        formulas_out: dict[str, Any] = {}
        for row in ws[config["range"]]:
            for cell in row:
                if cell.data_type == "f":
                    formulas_out[cell.coordinate] = {
                        "formula": cell.value,
                        "cached": json_value(value_ws[cell.coordinate].value),
                    }
                    total += 1
        result["worksheets"][sheet_name] = {
            "inputs": {
                address: json_value(value_ws[address].value)
                for address in config["inputs"]
            },
            "formulas": formulas_out,
        }

    if total != 27:
        raise AssertionError(f"Expected 27 formula outputs, found {total}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUTPUT), "formula_count": total, "bytes": OUTPUT.stat().st_size}))


if __name__ == "__main__":
    main()
