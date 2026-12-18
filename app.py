
import sys
from PIL import Image
from transformers import pipeline

MODEL_NAME = "depth-anything/Depth-Anything-V2-Small-hf"

# รับ path ของรูปจาก command line ถ้าไม่ใส่จะใช้ sample.jpg
image_path = sys.argv[1] if len(sys.argv) > 1 else "sample.jpg"
image = Image.open(image_path).convert("RGB")

# โหลดโมเดล (ครั้งแรกจะดาวน์โหลดไฟล์โมเดลก่อน)
print("Loading model...")
depth_estimator = pipeline("depth-estimation", model=MODEL_NAME)

# ประเมินความลึกของภาพ
print("Estimating depth...")
result = depth_estimator(image)
depth = result["depth"]  # ภาพขาวดำ: ยิ่งสว่าง = ยิ่งอยู่ใกล้

# เอาภาพต้นฉบับกับภาพความลึกมาวางเทียบกัน
depth_rgb = depth.convert("RGB").resize(image.size)
combined = Image.new("RGB", (image.width * 2, image.height))
combined.paste(image, (0, 0))
combined.paste(depth_rgb, (image.width, 0))

combined.save("result.jpg")
print("Saved result.jpg")
combined.show()