"""
Tests for Mock IFS API.
These run automatically in CI/CD via GitHub Actions on every push.
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ─── Health ──────────────────────────────────────────────────

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# ─── Purchase Orders ─────────────────────────────────────────

def test_get_valid_po():
    """A PO that exists in IFS should return 200 with full data."""
    response = client.get("/api/v1/purchaseorders/PO-2024-00441")
    assert response.status_code == 200
    data = response.json()
    assert data["po_number"] == "PO-2024-00441"
    assert data["total_amount"] == 10000.00
    assert data["supplier_id"] == "SUP-1042"
    assert len(data["line_items"]) == 1


def test_get_missing_po():
    """A PO that doesn't exist should return 404 — not 500."""
    response = client.get("/api/v1/purchaseorders/PO-FAKE-99999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_list_pos_by_supplier():
    response = client.get("/api/v1/purchaseorders/?supplier_id=SUP-1042")
    assert response.status_code == 200
    data = response.json()
    assert all(po["supplier_id"] == "SUP-1042" for po in data)


# ─── Vendors ─────────────────────────────────────────────────

def test_get_approved_vendor():
    response = client.get("/api/v1/vendors/SUP-1042")
    assert response.status_code == 200
    data = response.json()
    assert data["approved"] is True
    assert data["bank_account_verified"] is True


def test_get_unapproved_vendor():
    """Unapproved vendors should still return data — the agent decides what to do."""
    response = client.get("/api/v1/vendors/SUP-9999")
    assert response.status_code == 200
    data = response.json()
    assert data["approved"] is False


def test_get_missing_vendor():
    response = client.get("/api/v1/vendors/SUP-FAKE")
    assert response.status_code == 404


# ─── Goods Receipts ──────────────────────────────────────────

def test_get_goods_receipt_for_received_po():
    """PO-2024-00441 has a complete goods receipt — should return 200."""
    response = client.get("/api/v1/goodsreceipts/by-po/PO-2024-00441")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "COMPLETE"
    assert data["po_number"] == "PO-2024-00441"


def test_get_goods_receipt_for_unreceived_po():
    """
    PO-2024-00388 (compressor overhaul) has no goods receipt yet.
    This should return 404 and our Matching Agent should flag it as an exception.
    """
    response = client.get("/api/v1/goodsreceipts/by-po/PO-2024-00388")
    assert response.status_code == 404
    assert "receipt" in response.json()["detail"].lower()


def test_partial_goods_receipt():
    """PO-2024-00502 has a partial receipt — only 8 of 10 scale inhibitor drums."""
    response = client.get("/api/v1/goodsreceipts/by-po/PO-2024-00502")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "PARTIAL"
    scale_inhibitor = next(
        item for item in data["line_items"] if item["po_line_number"] == 2
    )
    assert scale_inhibitor["quantity_received"] == 8.0  # only 8 of 10 received


# ─── GL Accounts ─────────────────────────────────────────────

def test_list_gl_accounts():
    response = client.get("/api/v1/gl/accounts")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_valid_gl_account():
    response = client.get("/api/v1/gl/accounts/6100-OPEX-EQUIP")
    assert response.status_code == 200
    data = response.json()
    assert data["active"] is True


# ─── Invoice Posting ─────────────────────────────────────────

def test_post_valid_invoice():
    """Post a clean approved invoice to IFS GL."""
    payload = {
        "po_number": "PO-2024-00441",
        "supplier_id": "SUP-1042",
        "invoice_number": "INV-PB-2024-8821",
        "invoice_date": "2024-10-16",
        "amount": 10000.00,
        "currency": "USD",
        "gl_account": "6100-OPEX-EQUIP",
        "approved_by": "AUTO_AGENT",
        "notes": "3-way match passed. Auto-approved."
    }
    response = client.post("/api/v1/invoices", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "IFS-TXN-" in data["ifs_transaction_id"]


def test_post_invoice_invalid_gl():
    """Posting to a non-existent GL account should fail."""
    payload = {
        "po_number": "PO-2024-00441",
        "supplier_id": "SUP-1042",
        "invoice_number": "INV-TEST-0001",
        "invoice_date": "2024-10-16",
        "amount": 5000.00,
        "currency": "USD",
        "gl_account": "9999-FAKE-ACCOUNT",
        "approved_by": "AUTO_AGENT"
    }
    response = client.post("/api/v1/invoices", json=payload)
    assert response.status_code == 400
