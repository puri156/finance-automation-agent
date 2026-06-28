"""
Realistic mock IFS data for Kodiak Gas Services AP automation.
These mirror actual IFS field names and data structures.
In production, these would be live IFS database queries.
"""

from datetime import date

# ─── Purchase Orders ─────────────────────────────────────────

PURCHASE_ORDERS = {
    "PO-2024-00441": {
        "po_number": "PO-2024-00441",
        "supplier_id": "SUP-1042",
        "supplier_name": "Permian Basin Industrial Supply Co.",
        "status": "OPEN",
        "created_date": date(2024, 10, 1),
        "expected_delivery_date": date(2024, 10, 15),
        "total_amount": 10000.00,
        "currency": "USD",
        "site_code": "TX-PERMIAN-01",
        "line_items": [
            {
                "line_number": 1,
                "description": "Gate Valve 4-inch 600# ANSI Flanged",
                "quantity": 100.0,
                "unit_price": 100.00,
                "total": 10000.00,
                "unit_of_measure": "EA"
            }
        ]
    },
    "PO-2024-00502": {
        "po_number": "PO-2024-00502",
        "supplier_id": "SUP-2087",
        "supplier_name": "Gulf Coast Chemical Solutions LLC",
        "status": "OPEN",
        "created_date": date(2024, 10, 5),
        "expected_delivery_date": date(2024, 10, 20),
        "total_amount": 24500.00,
        "currency": "USD",
        "site_code": "TX-EAGLE-FORD-03",
        "line_items": [
            {
                "line_number": 1,
                "description": "Corrosion Inhibitor CI-3000 (55-gal drum)",
                "quantity": 50.0,
                "unit_price": 420.00,
                "total": 21000.00,
                "unit_of_measure": "DRM"
            },
            {
                "line_number": 2,
                "description": "Scale Inhibitor SI-1100 (55-gal drum)",
                "quantity": 10.0,
                "unit_price": 350.00,
                "total": 3500.00,
                "unit_of_measure": "DRM"
            }
        ]
    },
    "PO-2024-00388": {
        "po_number": "PO-2024-00388",
        "supplier_id": "SUP-0531",
        "supplier_name": "Lone Star Compressor Services Inc.",
        "status": "OPEN",
        "created_date": date(2024, 9, 15),
        "expected_delivery_date": date(2024, 10, 1),
        "total_amount": 87500.00,
        "currency": "USD",
        "site_code": "TX-PERMIAN-02",
        "line_items": [
            {
                "line_number": 1,
                "description": "Compressor Overhaul - CAT G3516 Unit #7",
                "quantity": 1.0,
                "unit_price": 75000.00,
                "total": 75000.00,
                "unit_of_measure": "EA"
            },
            {
                "line_number": 2,
                "description": "Parts and materials - overhaul kit",
                "quantity": 1.0,
                "unit_price": 12500.00,
                "total": 12500.00,
                "unit_of_measure": "LOT"
            }
        ]
    }
}

# ─── Vendors ─────────────────────────────────────────────────

VENDORS = {
    "SUP-1042": {
        "supplier_id": "SUP-1042",
        "name": "Permian Basin Industrial Supply Co.",
        "tax_id": "74-2891034",
        "payment_terms": "NET30",
        "approved": True,
        "bank_account_verified": True,
        "contact_email": "ap@pbindustrial.com",
        "address": "4400 Industrial Blvd, Midland, TX 79701",
        "category": "EQUIPMENT"
    },
    "SUP-2087": {
        "supplier_id": "SUP-2087",
        "name": "Gulf Coast Chemical Solutions LLC",
        "tax_id": "76-4412908",
        "payment_terms": "NET60",
        "approved": True,
        "bank_account_verified": True,
        "contact_email": "invoices@gulfcoastchem.com",
        "address": "1200 Refinery Row, Houston, TX 77001",
        "category": "CHEMICALS"
    },
    "SUP-0531": {
        "supplier_id": "SUP-0531",
        "name": "Lone Star Compressor Services Inc.",
        "tax_id": "75-3309812",
        "payment_terms": "NET30",
        "approved": True,
        "bank_account_verified": True,
        "contact_email": "billing@lonestarcompressor.com",
        "address": "8800 Compressor Way, Odessa, TX 79762",
        "category": "SERVICES"
    },
    "SUP-9999": {
        "supplier_id": "SUP-9999",
        "name": "Unknown Vendor Corp",
        "tax_id": "00-0000000",
        "payment_terms": "NET30",
        "approved": False,
        "bank_account_verified": False,
        "contact_email": "unknown@unknown.com",
        "address": "Unknown",
        "category": "UNKNOWN"
    }
}

# ─── Goods Receipts ──────────────────────────────────────────

GOODS_RECEIPTS = {
    "PO-2024-00441": {
        "receipt_number": "GR-2024-00891",
        "po_number": "PO-2024-00441",
        "supplier_id": "SUP-1042",
        "received_date": date(2024, 10, 14),
        "received_by": "J.Martinez",
        "site_code": "TX-PERMIAN-01",
        "status": "COMPLETE",
        "line_items": [
            {
                "po_line_number": 1,
                "description": "Gate Valve 4-inch 600# ANSI Flanged",
                "quantity_received": 100.0,
                "received_date": date(2024, 10, 14),
                "condition": "GOOD"
            }
        ]
    },
    "PO-2024-00502": {
        "receipt_number": "GR-2024-00934",
        "po_number": "PO-2024-00502",
        "supplier_id": "SUP-2087",
        "received_date": date(2024, 10, 19),
        "received_by": "R.Thompson",
        "site_code": "TX-EAGLE-FORD-03",
        "status": "PARTIAL",
        "line_items": [
            {
                "po_line_number": 1,
                "description": "Corrosion Inhibitor CI-3000",
                "quantity_received": 50.0,
                "received_date": date(2024, 10, 19),
                "condition": "GOOD"
            },
            {
                "po_line_number": 2,
                "description": "Scale Inhibitor SI-1100",
                "quantity_received": 8.0,
                "received_date": date(2024, 10, 19),
                "condition": "GOOD"
            }
        ]
    }
    # PO-2024-00388 intentionally has no goods receipt yet
    # This will trigger an exception in our matching agent
}

# ─── GL Accounts ─────────────────────────────────────────────

GL_ACCOUNTS = {
    "6100-OPEX-EQUIP": {
        "account_code": "6100-OPEX-EQUIP",
        "description": "Operating Expense - Equipment & Parts",
        "account_type": "EXPENSE",
        "cost_center": "FIELD-OPS",
        "active": True
    },
    "6200-OPEX-CHEM": {
        "account_code": "6200-OPEX-CHEM",
        "description": "Operating Expense - Chemicals & Treating",
        "account_type": "EXPENSE",
        "cost_center": "FIELD-OPS",
        "active": True
    },
    "6300-OPEX-MAINT": {
        "account_code": "6300-OPEX-MAINT",
        "description": "Operating Expense - Maintenance & Repairs",
        "account_type": "EXPENSE",
        "cost_center": "FIELD-OPS",
        "active": True
    },
    "7100-CAPEX-EQUIP": {
        "account_code": "7100-CAPEX-EQUIP",
        "description": "Capital Expenditure - Equipment",
        "account_type": "ASSET",
        "cost_center": "CAPITAL-PROJ",
        "active": True
    }
}
