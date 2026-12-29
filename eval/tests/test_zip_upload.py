"""Local ZIP upload limits and backward compatibility with JSON clients."""
import base64
from http.client import HTTPConnection
import io
import json
from pathlib import Path
import sys
import threading
from urllib.parse import quote
import zipfile

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "codebase"))
import server
import service


def archive():
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("project/app.js", "const test = 1;")
        z.writestr("project/node_modules/pkg/index.js", "ignored")
    return buffer.getvalue()


@pytest.fixture
def client():
    with server.make_server("127.0.0.1", 0) as httpd:
        thread = threading.Thread(target=httpd.serve_forever, kwargs={"poll_interval": 0.02})
        thread.start()
        connection = HTTPConnection(*httpd.server_address, timeout=5)
        try:
            yield connection
        finally:
            connection.close()
            httpd.shutdown()
            thread.join()


def test_zip_upload_and_legacy_json(client):
    client.request("GET", "/api/options")
    limits = json.load(client.getresponse())
    assert limits["max_zip_mb"] * 1024**2 == service.MAX_ZIP_BYTES
    assert server.MAX_SCAN_BODY >= 4 * ((service.MAX_ZIP_BYTES + 2) // 3) + 1024
    data = archive()
    options = {"ten_file": "Dự án.zip", "che_do": "rule", "so_chu_the_luy_ke": 12}
    for content, headers in [
        (data, {"Content-Type": "application/zip",
                "X-LexFlow-Options": quote(json.dumps(options, ensure_ascii=False))}),
        (json.dumps(dict(options, zip_base64=base64.b64encode(data).decode())),
         {"Content-Type": "application/json"}),
    ]:
        client.request("POST", "/api/scan", content, headers)
        response = client.getresponse()
        result = json.load(response)
        assert response.status == 201
        assert result["nguon"]["ten"] == "Dự án"
        assert result["thong_ke"]["so_file"] == 1
        assert result["che_do"] == "rule"
        assert "so_chu_the_luy_ke" not in result["thieu_thong_tin"]


def test_reject_oversize_before_reading(client):
    client.request("POST", "/api/scan", headers={
        "Content-Type": "application/zip", "Content-Length": str(service.MAX_ZIP_BYTES + 1)})
    response = client.getresponse()
    assert response.status == 413
    assert json.load(response)["loi"] == "qua_lon"


@pytest.mark.parametrize("valid", [True, False])
def test_zip_is_uploaded_in_chunks_and_cleaned_up(client, monkeypatch, valid):
    original_scan = service.scan
    uploads = []

    def capture(body, *, zip_data):
        uploads.append(zip_data)
        return original_scan(body, zip_data=zip_data)

    monkeypatch.setattr(service, "scan", capture)
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr("assets/video.mp4", bytes(service.MIB + 1))
        z.writestr("app.ts", "const x = 1;")
    content = data.getvalue() if valid else data.getvalue()[:-22]
    monkeypatch.setattr(service, "MAX_ZIP_BYTES", len(content))
    client.request("POST", "/api/scan", content, {"Content-Type": "application/zip"})
    response = client.getresponse()
    assert response.status == (201 if valid else 400)
    assert len(uploads) == 1 and uploads[0].closed
    if valid:
        assert json.load(response)["thong_ke"]["so_file"] == 1


def test_compressed_and_extracted_limits(monkeypatch):
    data = archive()
    monkeypatch.setattr(service, "MAX_ZIP_BYTES", len(data))
    assert list(service.files_from_zip(data)) == ["app.js"]
    with pytest.raises(service.ServiceError) as error:
        service.files_from_zip(data + b"x")
    assert error.value.status == 413
    monkeypatch.setattr(service, "MAX_ZIP_TOTAL", 1)
    with pytest.raises(service.ServiceError) as error:
        service.files_from_zip(data)
    assert error.value.status == 413
