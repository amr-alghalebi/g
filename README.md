# Matami API (FastAPI) – Render Free Setup

## Local run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://127.0.0.1:8000/v1/health
```

## Deploy on Render (free)
1) Create a new **GitHub repository** and push these files.
2) On Render, click **New > Blueprint** and select your repo (it reads `render.yaml`).
3) Confirm service. Plan: **Free**. Render will build & deploy.
4) After deploy, test:
   - `GET https://<your-service>.onrender.com/v1/health`
   - `GET https://<your-service>.onrender.com/v1/catalog/products?categoryId=spices`
   - `POST https://<your-service>.onrender.com/v1/auth/otp/request` with JSON: `{ "phone": "+9677xxxxxxx" }`
   - `POST https://<your-service>.onrender.com/v1/auth/otp/verify` with JSON: `{ "phone": "+9677...", "code": "1234" }`

## Notes
- هذا API تجريبي لبدء التشغيل فقط. لاحقًا أضف قواعد بيانات، مصادقة JWT حقيقية، وإدارة منتجات.
- يمكنك تعديل المسار الأساسي في الكود (`/v1/...`) بما يناسبك.