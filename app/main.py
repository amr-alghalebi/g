from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
import os

app = FastAPI(title="Matami Supplies API", version="1.0.0")

class OTPRequest(BaseModel):
    phone: str

class OTPVerify(BaseModel):
    phone: str
    code: str

class ProductVariant(BaseModel):
    sku: str
    weightGram: int
    price: float
    inStock: bool = True

class Product(BaseModel):
    id: str
    nameAr: str
    nameEn: Optional[str] = None
    categoryId: str
    imageUrl: Optional[str] = None
    origin: Optional[str] = None
    variants: List[ProductVariant] = []

SAMPLE_PRODUCTS = [
    Product(
        id="p-spice-001", nameAr="بهار كبسة", nameEn="Kabsa Spice",
        categoryId="spices", imageUrl="https://example.com/img/kabsa.jpg", origin="India",
        variants=[
            ProductVariant(sku="KBSA-500", weightGram=500, price=6.5, inStock=True),
            ProductVariant(sku="KBSA-1000", weightGram=1000, price=12.0, inStock=True),
        ]
    ),
    Product(
        id="p-spice-002", nameAr="بهار شاورما", nameEn="Shawarma Spice",
        categoryId="spices", imageUrl="https://example.com/img/shawarma.jpg", origin="India",
        variants=[
            ProductVariant(sku="SHWR-500", weightGram=500, price=6.0, inStock=True),
        ]
    ),
]

@app.get("/v1/health")
def health():
    return {"status": "ok"}

@app.post("/v1/auth/otp/request")
def otp_request(payload: OTPRequest):
    # Demo only
    if not payload.phone.startswith("+"):
        raise HTTPException(status_code=400, detail="Invalid phone format, include country code like +967...")
    return {"status": "ok", "message": "OTP sent (demo)", "phone": payload.phone}

@app.post("/v1/auth/otp/verify")
def otp_verify(payload: OTPVerify):
    # Demo: accept code '1234' only
    if payload.code != "1234":
        raise HTTPException(status_code=401, detail="Invalid OTP code")
    return {"status": "ok", "token": "demo-jwt-token"}

@app.get("/v1/catalog/products", response_model=List[Product])
def list_products(categoryId: Optional[str] = Query(default=None)):
    if categoryId:
        return [p for p in SAMPLE_PRODUCTS if p.categoryId == categoryId]
    return SAMPLE_PRODUCTS