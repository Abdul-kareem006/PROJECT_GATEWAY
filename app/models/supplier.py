from pydantic import BaseModel
from typing import List, Optional

# ---------------------------------
# Supplier Application Creation
# ---------------------------------
class SupplierApplicationCreate(BaseModel):
    company_name: str
    certifications: List[str]
    component_types: List[str]

# ---------------------------------
# Supplier Application - DB Model
# ---------------------------------
class SupplierApplicationDB(SupplierApplicationCreate):
    supplier_application_id: str
    status: str

# ---------------------------------
# Supplier Activation Schema ✅
# ---------------------------------
class SupplierActivation(BaseModel):
    supplier_application_id: str
    supplier_id: Optional[str] = None   # make this optional for auto-generation
