import io
import os
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import deliverable_check as dc


def xlsx(rows_per_sheet):
  """A minimal workbook: one sheet per entry, each with that many rows."""
  buf = io.BytesIO()
  with zipfile.ZipFile(buf, "w") as z:
    sheets = "".join(f'<sheet name="S{i}" sheetId="{i}" r:id="rId{i}"/>' for i in range(1, len(rows_per_sheet) + 1))
    z.writestr("xl/workbook.xml", f'<workbook xmlns:r="r"><sheets>{sheets}</sheets></workbook>')
    for i, n in enumerate(rows_per_sheet, 1):
      rows = "".join(f'<row r="{r}"><c r="A{r}"><v>1</v></c></row>' for r in range(1, n + 1))
      z.writestr(f"xl/worksheets/sheet{i}.xml", f"<worksheet><sheetData>{rows}</sheetData></worksheet>")
  return buf.getvalue()


def findings(tmp_path, files):
  for name, data in files.items():
    (tmp_path / name).write_bytes(data if isinstance(data, bytes) else data.encode())
  return "\n".join(dc.check(sorted(tmp_path.iterdir())))


def test_empty_file(tmp_path):
  assert "plan.dxf: empty" in findings(tmp_path, {"plan.dxf": b""})


def test_placeholder_text(tmp_path):
  out = findings(tmp_path, {"basis.md": "# Design Basis\n\nThis is a dummy design basis."})
  assert "basis.md: placeholder text" in out


def test_real_text_is_clean(tmp_path):
  text = "# Design Basis\n\n" + "The roof diaphragm carries 42 plf at line A per DC-02 4.1. " * 10
  assert findings(tmp_path, {"basis.md": text}) == ""


def test_csv_rows_that_do_not_match_header(tmp_path):
  out = findings(tmp_path, {"m.csv": "a,b,c,d\n1,2,3,4\n1,2\n1,2\n"})
  assert "m.csv: 2 of 3 rows have a different number of fields than the header (4)" in out


def test_quoted_commas_are_one_field(tmp_path):
  assert findings(tmp_path, {"m.csv": 'a,b\n1,"x, y"\n'}) == ""


def test_identical_copies(tmp_path):
  out = findings(tmp_path, {"cup.xlsx": xlsx([5]), "lab.xlsx": xlsx([5])})
  assert "identical" in out and "cup.xlsx" in out and "lab.xlsx" in out


def test_near_empty_worksheets(tmp_path):
  out = findings(tmp_path, {"sched.xlsx": xlsx([2, 2, 9])})
  assert "sched.xlsx: sheets S1, S2 have at most one data row" in out


def test_zip_members_are_checked(tmp_path):
  buf = io.BytesIO()
  with zipfile.ZipFile(buf, "w") as z:
    z.writestr("design_basis.md", "Initial version.")
    z.writestr("plan.dxf", "")
  out = findings(tmp_path, {"submission.zip": buf.getvalue()})
  assert "submission.zip/design_basis.md: placeholder text" in out
  assert "submission.zip/plan.dxf: empty" in out


def test_bad_zip(tmp_path):
  assert "out.zip: not a readable zip" in findings(tmp_path, {"out.zip": b"PK\x03\x04junk"})


def run_main(tmp_path, capsys, *names):
  marker = tmp_path / "marker"
  marker.write_text("")
  os.utime(marker, (1, 1))
  work = tmp_path / "work"
  work.mkdir()
  (work / "input.pdf").write_bytes(b"x")
  os.utime(work / "input.pdf", (0, 0))  # given with the task, older than the marker
  for n in names:
    (work / n).write_text("W12x26, span 30 ft, checked")
  dc.main(str(marker), [str(work)])
  return capsys.readouterr().out.splitlines()


def test_missing_deliverable_is_reported(tmp_path, capsys):
  assert run_main(tmp_path, capsys) == [dc.MISSING]


def test_hidden_files_are_not_deliverables(tmp_path, capsys):
  assert run_main(tmp_path, capsys, ".cache") == [dc.MISSING]


def test_saved_deliverable_is_not_missing(tmp_path, capsys):
  assert run_main(tmp_path, capsys, "memo.md") == []
