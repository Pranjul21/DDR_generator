from fastapi import FastAPI, UploadFile, File
import shutil
import os

from extractor import extract_pdf_data
from ai_engine import generate_ddr
from report_generator import generate_html_report

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/generate-ddr/")
async def generate_ddr_api(
    inspection: UploadFile = File(...),
    thermal: UploadFile = File(...)
):
    inspection_path = f"{UPLOAD_DIR}/{inspection.filename}"
    thermal_path = f"{UPLOAD_DIR}/{thermal.filename}"

    with open(inspection_path, "wb") as f:
        shutil.copyfileobj(inspection.file, f)

    with open(thermal_path, "wb") as f:
        shutil.copyfileobj(thermal.file, f)

    inspection_data = extract_pdf_data(inspection_path, "outputs/inspection_images")
    thermal_data = extract_pdf_data(thermal_path, "outputs/thermal_images")

    ddr_text = generate_ddr(
        inspection_data["text"],
        thermal_data["text"]
    )

    all_images = inspection_data["images"] + thermal_data["images"]

    report_path = generate_html_report(ddr_text, all_images)

    return {
        "message": "DDR Generated Successfully",
        "report_path": report_path
    }