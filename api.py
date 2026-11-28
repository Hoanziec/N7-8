import json
from pathlib import Path
import numpy as np
import tensorflow as tf
from fastapi import FastAPI, UploadFile, File, HTTPException
from PIL import Image, UnidentifiedImageError
from io import BytesIO

ROOT=Path(__file__).parent
MODEL_PATH=ROOT/"models"/"greensort.keras"
LABEL_PATH=ROOT/"models"/"class_names.json"
app=FastAPI(title="GreenSort AI API",version="1.0")
model=None
classes=[]
@app.on_event("startup")
def load_model():
    global model,classes
    if MODEL_PATH.exists() and LABEL_PATH.exists():
        model=tf.keras.models.load_model(MODEL_PATH)
        classes=json.loads(LABEL_PATH.read_text(encoding="utf-8"))
@app.get("/health")
def health():
    return {"status":"ok","model_loaded":model is not None}
@app.post("/predict")
async def predict(file: UploadFile=File(...)):
    if model is None:
        raise HTTPException(503,"Chưa có model. Hãy tải RealWaste và chạy python train.py trước.")
    if file.content_type not in ("image/jpeg","image/png","image/webp"):
        raise HTTPException(415,"Chỉ hỗ trợ JPG, PNG hoặc WEBP.")
    raw=await file.read()
    if len(raw)>8*1024*1024:
        raise HTTPException(413,"Ảnh tối đa 8 MB.")
    try:
        image=Image.open(BytesIO(raw)).convert("RGB").resize((224,224))
    except (UnidentifiedImageError, OSError):
        raise HTTPException(400,"Tệp tải lên không phải ảnh hợp lệ.")
    arr=np.asarray(image,dtype=np.float32)
    probs=model.predict(np.expand_dims(arr,0),verbose=0)[0]
    order=np.argsort(probs)[::-1][:3]
    idx=int(order[0]); confidence=float(probs[idx])
    return {
      "label":classes[idx],
      "label_vi":{
       "Cardboard":"Bìa carton","Food Organics":"Rác hữu cơ thực phẩm","Glass":"Thủy tinh",
       "Metal":"Kim loại","Miscellaneous Trash":"Rác khác","Paper":"Giấy","Plastic":"Nhựa",
       "Textile Trash":"Vải / dệt may","Vegetation":"Thực vật"
      }.get(classes[idx],classes[idx]),
      "confidence":confidence,
      "uncertain":confidence<0.60,
      "top_predictions":[{"label":classes[int(i)],"probability":float(probs[int(i)])} for i in order]
    }
