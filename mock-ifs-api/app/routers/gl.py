import uuid
from datetime import datetime
from fastapi import APIRouter, HTTPException
from app.models.ifs_models import GLAccount, InvoicePost, InvoicePostResponse
from app.data.ifs_data import GL_ACCOUNTS

router = APIRouter(tags=["General Ledger"])

# In-memory store for posted invoices (in production this is the IFS database)
POSTED_INVOICES = {}


@router.get("/api/v1/gl/accounts", response_model=list[GLAccount])
def list_gl_accounts(active: bool = None):
    """
    List available GL accounts for invoice posting.
    The Orchestrator uses this to validate the GL account before posting.
    """
    results = list(GL_ACCOUNTS.values())
    if active is not None:
        results = [a for a in results if a["active"] == active]
    return results


@router.get("/api/v1/gl/accounts/{account_code}", response_model=GLAccount)
def get_gl_account(account_code: str):
    account = GL_ACCOUNTS.get(account_code)
    if not account:
        raise HTTPException(
            status_code=404,
            detail=f"GL Account {account_code} not found in IFS"
        )
    return account


@router.post("/api/v1/invoices", response_model=InvoicePostResponse)
def post_invoice(invoice: InvoicePost):
    """
    Post an approved invoice to IFS for payment processing.
    This is the FINAL step — only called after the full AP process completes.

    In production IFS, this would:
    1. Create an AP transaction in IFS
    2. Debit the specified GL account
    3. Credit accounts payable
    4. Schedule payment per vendor payment terms
    """
    # Validate GL account exists
    if invoice.gl_account not in GL_ACCOUNTS:
        raise HTTPException(
            status_code=400,
            detail=f"GL Account {invoice.gl_account} is not valid"
        )

    # Generate a realistic IFS transaction ID
    transaction_id = f"IFS-TXN-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"

    # Store it (audit trail in mock)
    POSTED_INVOICES[transaction_id] = {
        **invoice.dict(),
        "transaction_id": transaction_id,
        "posted_at": datetime.now().isoformat(),
        "payment_status": "SCHEDULED"
    }

    return InvoicePostResponse(
        success=True,
        ifs_transaction_id=transaction_id,
        message=f"Invoice {invoice.invoice_number} posted successfully. "
                f"Payment scheduled per {invoice.approved_by} approval."
    )


@router.get("/api/v1/invoices/{transaction_id}")
def get_posted_invoice(transaction_id: str):
    """Check the status of a posted invoice."""
    invoice = POSTED_INVOICES.get(transaction_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return invoice
