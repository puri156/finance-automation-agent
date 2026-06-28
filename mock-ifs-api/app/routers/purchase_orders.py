from fastapi import APIRouter, HTTPException
from app.models.ifs_models import PurchaseOrder
from app.data.ifs_data import PURCHASE_ORDERS

router = APIRouter(prefix="/api/v1/purchaseorders", tags=["Purchase Orders"])


@router.get("/{po_number}", response_model=PurchaseOrder)
def get_purchase_order(po_number: str):
    """
    Fetch a single Purchase Order by PO number.
    The Matching Agent calls this to verify the invoice references a real PO.
    """
    po = PURCHASE_ORDERS.get(po_number)
    if not po:
        raise HTTPException(
            status_code=404,
            detail=f"Purchase Order {po_number} not found in IFS"
        )
    return po


@router.get("/", response_model=list[PurchaseOrder])
def list_purchase_orders(supplier_id: str = None, status: str = None):
    """
    List POs with optional filters.
    Useful for the AP clerk to see all open POs for a supplier.
    """
    results = list(PURCHASE_ORDERS.values())

    if supplier_id:
        results = [po for po in results if po["supplier_id"] == supplier_id]
    if status:
        results = [po for po in results if po["status"] == status]

    return results
