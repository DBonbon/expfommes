# src/documentation/page_catalog/__init__.py
"""
Page Catalog monitor for the Fommes Administrator Guide.

This folder holds both the code and its data:
  catalog.yaml         human-maintained meaning (the backend never writes human fields)
  backend-state.json   generated structural snapshot
  review-report.md     generated review report

The one machine-written catalog key is `reviewed_fingerprint`, and only on
explicit request (--baseline / --mark-reviewed).
"""