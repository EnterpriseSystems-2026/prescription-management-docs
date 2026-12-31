from pathlib import Path
import re
import sys

import yaml
from openapi_spec_validator import validate

root = Path("03-system-design/contracts")
spec = yaml.safe_load((root / "openapi.yaml").read_text(encoding="utf-8"))
validate(spec)
assert spec["openapi"].startswith("3.1.")
prefix = spec["servers"][0]["url"]
source = Path(sys.argv[1]) / "tests/PrescriptionManagement.Api.Tests/ReadinessTests.cs"
expected = set(re.findall(r'\("(/api/v1/[^"]+)", "(\w+)"\)', source.read_text(encoding="utf-8")))
operations = {(prefix + path, method): operation
              for path, item in spec["paths"].items()
              for method, operation in item.items()
              if method in {"get", "put", "patch", "post", "delete", "options", "head", "trace"}}
assert len(expected) == 18 and expected == operations.keys(), expected ^ operations.keys()
walkthrough = (root / "README.md").read_text(encoding="utf-8")
for (path, method), operation in operations.items():
    assert f"`{method.upper()} {path[len(prefix):]}`" in walkthrough, path
    name = operation["operationId"]
    success = {"openRequest": "201", "logout": "204"}.get(name, "200")
    response = operation["responses"][success]
    headers = response.get("headers", {})
    assert ("X-Operation-Version" in headers) == (name in {"openRequest", "getRequest"}), name
    assert ("X-Audit-Cursor" in headers) == (name == "listAuditEvents"), name
    refs = {p.get("$ref", "").split("/")[-1] for p in operation.get("parameters", [])}
    if method != "get" and "/prescriptions/" in path:
        assert {"OperationId", "OperationVersion", "Context", "Csrf"} <= refs, name

schemas = spec["components"]["schemas"]
assert schemas["ReconcileResult"]["required"] == ["operationStatus"]
assert "operationResolved" in schemas["Problem"]["properties"]["code"]["enum"]
assert schemas["AuditPage"]["properties"]["events"]["items"]["properties"]["targetRef"]["type"] == "null"
print("Validated OpenAPI 3.1, 18 API method/path pairs and recovery headers")

# Check explicit JSON examples against their response or input schema.
# YAML timestamps represent JSON strings on the wire.
import json
from jsonschema import Draft202012Validator

wire = json.loads(json.dumps(spec, default=lambda value: value.isoformat()))
validator = Draft202012Validator(wire)
count = 0
for path, item in wire["paths"].items():
    for method, operation in item.items():
        if "operationId" not in operation:
            continue
        for status, message in {**operation["responses"], "input": operation.get("requestBody", {})}.items():
            if "$ref" in message:
                message = wire["components"]["responses"][message["$ref"].split("/")[-1]]
            for media in message.get("content", {}).values():
                samples = [example["value"] for example in media.get("examples", {}).values()]
                if "example" in media:
                    samples.append(media["example"])
                for sample in samples:
                    errors = list(validator.evolve(schema=media["schema"]).iter_errors(sample))
                    if errors:
                        raise ValueError((path, method, status, errors[0].json_path, errors[0].validator))
                    count += 1
print(count, "JSON examples validated across operations")
