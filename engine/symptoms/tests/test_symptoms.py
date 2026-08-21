import os,time
from engine.symptoms import DETECTORS,Severity,detect_duplicates,detect_phantom_refs,detect_version_sprawl,run_all_symptoms

def test_registry_has_all_40_functions():
    assert len(DETECTORS)==40
    assert len({f.__name__ for f in DETECTORS})==40
def test_structural_detectors(tmp_path):
    (tmp_path/"paper_v1.md").write_text("old")
    (tmp_path/"paper_v2.md").write_text("new")
    (tmp_path/"links.md").write_text("[missing](gone.md)")
    assert detect_version_sprawl(tmp_path)[0].symptom_id=="S02"
    assert detect_phantom_refs(tmp_path)[0].evidence["target"]=="gone.md"
def test_duplicates_and_report_serialization(tmp_path):
    (tmp_path/"a.txt").write_text("same")
    (tmp_path/"b.txt").write_text("same")
    duplicate=detect_duplicates(tmp_path)[0]
    assert duplicate.severity is Severity.MEDIUM
    report=run_all_symptoms(tmp_path); payload=report.to_dict()
    assert payload["folder_path"]==str(tmp_path)
    assert payload["count"]==len(payload["results"])
def test_missing_folder_rejected(tmp_path):
    import pytest
    with pytest.raises(NotADirectoryError): run_all_symptoms(tmp_path/"missing")
