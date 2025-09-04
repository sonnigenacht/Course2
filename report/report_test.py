import json
import report
import pytest


@pytest.fixture # we use here fixture to generate report data once for all the functions, WITH @pytest.fixture - we just decorate it
def report_json():
    print("\n[ Fixture ]: requested...")
    report.generate_report()

    with open("report.json") as file: # context manager! it opens in reading mode "r" by default
        print("[ Fixture ]: ...return report data")
        return json.load(file)


def test_report_json(report_json): # whether or not the text is generated correctly
    print("[ Test ]: recieved -", report_json) # here we get 
    assert type(report_json) == dict


def test_report_fields(report_json):
    print("[ Test ]: recieved -", report_json)
    assert "timestamp" in report_json
    assert "status" in report_json