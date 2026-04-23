#!/usr/bin/env python3
"""Emit a MetricKit payload envelope stub matching metrickit-payload-envelope.schema.json."""

import json, datetime

stub = {
    "app_version": "",
    "build": "",
    "os_version": "",
    "device_model": "",
    "payload_type": "MXMetricPayload",
    "received_at": datetime.datetime.utcnow().isoformat() + "Z",
    "body": {}
}

print(json.dumps(stub, indent=2))
