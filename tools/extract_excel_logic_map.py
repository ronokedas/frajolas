from __future__ import annotations

import json
import sys
from datetime import date, datetime, time
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

SOURCE = Path(r"C:\temp\planilha_frajola.xlsx")
OUTPUT = Path(r"C:\frajola-quant-desk\EXCEL_LOGIC_MAP.md")
TARGETS = {
    "Paridade e Variação PTAX": "A1:L24",
    "Extremo": "A1:C6",
    "Vtc": "A1:E21",
}


def plain(value: Any) -> str:
    if value is None:
        return "—"
    if isinstance(value, (datetime, date, time)):
        return value.isoformat()
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def main() -> int:
    if not SOURCE.is_file():
        raise FileNotFoundError(f"Planilha não encontrada: {SOURCE}")

    formulas = load_workbook(SOURCE, data_only=False, read_only=False)
    cached = load_workbook(SOURCE, data_only=True, read_only=False)
    missing = [name for name in TARGETS if name not in formulas.sheetnames]
    if missing:
        raise KeyError(f"Abas obrigatórias ausentes: {missing}")

    lines = [
        "# EXCEL_LOGIC_MAP — Frajola Quant Desk",
        "",
        "- Origem: " + str(SOURCE),
        "- Extração: " + datetime.now().astimezone().isoformat(timespec="seconds"),
        "- Escopo: somente Paridade e Variação PTAX, Extremo e Vtc.",
        "- Método: openpyxl data_only=False (fórmulas) e data_only=True (cache).",
        "- A planilha original foi lida sem alterações.",
        "- A tabela lateral de contratos DI não será implementada.",
        "",
        "## Resumo",
        "",
        "| Aba | Intervalo mapeado | Fórmulas |",
        "|---|---|---:|",
    ]

    formula_total = 0
    formula_errors = []
    for sheet_name, ref in TARGETS.items():
        ws = formulas[sheet_name]
        cached_ws = cached[sheet_name]
        cells = ws[ref]
        formula_cells = [
            cell for row in cells for cell in row if cell.data_type == "f"
        ]
        formula_total += len(formula_cells)
        lines.append(f"| {sheet_name} | {ref} | {len(formula_cells)} |")
        lines.extend([
            "",
            f"## {sheet_name}",
            "",
            f"Intervalo de referência: {ref}",
            "",
            "| Célula | Fórmula original | Valor em cache |",
            "|---|---|---|",
        ])
        for row in cells:
            for cell in row:
                if cell.data_type == "f":
                    value = cached_ws[cell.coordinate].value
                    lines.append(
                        f"| {cell.coordinate} | {plain(cell.value)} | {plain(value)} |"
                    )
                    if isinstance(value, str) and value.startswith("#"):
                        formula_errors.append(
                            {"sheet": sheet_name, "cell": cell.coordinate, "value": value}
                        )

        lines.extend([
            "",
            "### Entradas, rótulos e constantes",
            "",
            "| Célula | Valor |",
            "|---|---|",
        ])
        for row in cells:
            for cell in row:
                if cell.value is not None and cell.data_type != "f":
                    lines.append(f"| {cell.coordinate} | {plain(cell.value)} |")
        lines.append("")

    if formula_total != 27:
        raise AssertionError(
            f"Esperadas 27 fórmulas nas três abas, encontradas {formula_total}"
        )

    lines.extend([
        "## Resultado da extração",
        "",
        f"- Fórmulas mapeadas: **{formula_total}** (15 Paridade/PTAX + 6 Extremo + 6 Vtc).",
        "- Fórmulas com erro em cache: " + str(len(formula_errors)),
        "- Valores em cache são referências históricas da última gravação do Excel, não cotações atuais.",
        "",
        "## Observações",
        "",
        "1. K9 na aba Paridade e Variação PTAX usa constante fixa +24; manter compatibilidade até decisão explícita.",
        "2. E20/E21 da aba Vtc são as fórmulas originais com sinal invertido; o produto usa as fórmulas corrigidas aprovadas e preserva as originais para auditoria.",
        "3. FRP0 exige o último candle M5 completamente fechado antes de 10h15, em America/Sao_Paulo.",
        "4. Este mapa é regenerado por tools/extract_excel_logic_map.py.",
        "",
        "### Erros de cache",
        "",
    ])
    if formula_errors:
        for error in formula_errors:
            lines.append(f"- {error['sheet']}!{error['cell']}: {error['value']}")
    else:
        lines.append("- Nenhum erro em cache nas fórmulas das três abas.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = {
        "output": str(OUTPUT),
        "sheets": len(TARGETS),
        "formula_total": formula_total,
        "formula_errors": formula_errors,
        "bytes": OUTPUT.stat().st_size,
        "lines": len(lines),
    }
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"ERRO: {type(error).__name__}: {error}", file=sys.stderr)
        raise
