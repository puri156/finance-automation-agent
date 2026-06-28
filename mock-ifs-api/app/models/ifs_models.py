from pydantic import BaseModel
from typing import Optional
from datetime import date


# ─── Purchase Order ───────────────────────────────────────────
# A PO is what Kodiak creates when they want to buy something.
# Example: "We want 100 valves from Supplier XYZ at $100 each"

class POLineItem(BaseModel):
    line_number: int
    description: str
    quantity: float
    unit_price: float
    total: float
    unit_of_measure: str        # e.g. "EA" (each), "GAL" (gallon)


class PurchaseOrder(BaseModel):
    po_number: str              # e.g. "PO-2024-00441"
    supplier_id: str            # links to the vendor record
    supplier_name: str
    status: str                 # OPEN, CLOSED, CANCELLED
    created_date: date
    expected_delivery_date: date
    total_amount: float
    currency: str               # "USD"
    site_code: str              # which Kodiak facility, e.g. "TX-PERMIAN-01"
    line_items: list[POLineItem]


# ─── Vendor / Supplier ────────────────────────────────────────
# Master record for every supplier Kodiak does business with.

class Vendor(BaseModel):
    supplier_id: str            # e.g. "SUP-1042"
    name: str
    tax_id: str                 # EIN for payment processing
    payment_terms: str          # e.g. "NET30", "NET60"
    approved: bool              # has finance approved this vendor?
    bank_account_verified: bool
    contact_email: str
    address: str
    category: str               # "EQUIPMENT", "SERVICES", "CHEMICALS"


# ─── Goods Receipt ───────────────────────────────────────────
# Confirmation that physical goods actually arrived at the site.
# Without this, Kodiak shouldn't pay — they might not have received anything.

class GoodsReceiptLineItem(BaseModel):
    po_line_number: int
    description: str
    quantity_received: float
    received_date: date
    condition: str              # "GOOD", "DAMAGED", "PARTIAL"


class GoodsReceipt(BaseModel):
    receipt_number: str         # e.g. "GR-2024-00891"
    po_number: str              # which PO this receipt is for
    supplier_id: str
    received_date: date
    received_by: str            # employee who confirmed receipt
    site_code: str
    status: str                 # "COMPLETE", "PARTIAL", "PENDING"
    line_items: list[GoodsReceiptLineItem]


# ─── GL Account ──────────────────────────────────────────────
# General Ledger accounts — where money gets posted in the books.
# Every expense goes to a specific GL account for accounting purposes.

class GLAccount(BaseModel):
    account_code: str           # e.g. "6200-OPEX-FIELD"
    description: str
    account_type: str           # "EXPENSE", "ASSET", "LIABILITY"
    cost_center: str            # which business unit owns this
    active: bool


# ─── Invoice Post (what we send TO IFS after approval) ────────
# After the AP process approves an invoice, we post it to IFS for payment.

class InvoicePost(BaseModel):
    po_number: str
    supplier_id: str
    invoice_number: str
    invoice_date: date
    amount: float
    currency: str
    gl_account: str
    approved_by: str            # "AUTO_AGENT" or employee ID
    notes: Optional[str] = None


class InvoicePostResponse(BaseModel):
    success: bool
    ifs_transaction_id: str     # IFS generates this on successful post
    message: str
