from fastapi import APIRouter, HTTPException
from app.models.ifs_models import Vendor
from app.data.ifs_data import VENDORS

router = APIRouter(prefix="/api/v1/vendors", tags=["Vendors"])


@router.get("/{supplier_id}", response_model=Vendor)
def get_vendor(supplier_id: str):
    """
    Fetch vendor master record by supplier ID.
    The Matching Agent checks this to verify the vendor is approved
    and bank account is verified before allowing payment.
    """
    vendor = VENDORS.get(supplier_id)
    if not vendor:
        raise HTTPException(
            status_code=404,
            detail=f"Vendor {supplier_id} not found in IFS"
        )
    return vendor


@router.get("/", response_model=list[Vendor])
def list_vendors(approved: bool = None, category: str = None):
    """
    List vendors with optional filters.
    """
    results = list(VENDORS.values())

    if approved is not None:
        results = [v for v in results if v["approved"] == approved]
    if category:
        results = [v for v in results if v["category"] == category]

    return results
