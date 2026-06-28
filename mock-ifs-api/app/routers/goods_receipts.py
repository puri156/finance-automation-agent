from fastapi import APIRouter, HTTPException
from app.models.ifs_models import GoodsReceipt
from app.data.ifs_data import GOODS_RECEIPTS

router = APIRouter(prefix="/api/v1/goodsreceipts", tags=["Goods Receipts"])


@router.get("/by-po/{po_number}", response_model=GoodsReceipt)
def get_goods_receipt_by_po(po_number: str):
    """
    Fetch the goods receipt for a given PO number.
    This is the third leg of the 3-way match.

    If no goods receipt exists for a PO, the invoice CANNOT be paid —
    we have no proof the goods actually arrived.
    """
    receipt = GOODS_RECEIPTS.get(po_number)
    if not receipt:
        raise HTTPException(
            status_code=404,
            detail=f"No goods receipt found for PO {po_number}. "
                   f"Goods may not have been received yet."
        )
    return receipt


@router.get("/{receipt_number}", response_model=GoodsReceipt)
def get_goods_receipt(receipt_number: str):
    """
    Fetch a specific goods receipt by receipt number.
    """
    for receipt in GOODS_RECEIPTS.values():
        if receipt["receipt_number"] == receipt_number:
            return receipt

    raise HTTPException(
        status_code=404,
        detail=f"Goods Receipt {receipt_number} not found in IFS"
    )
