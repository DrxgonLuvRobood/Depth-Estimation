
import sys
import torch
from PIL import Image, ImageDraw
from transformers import AutoImageProcessor, AutoModelForObjectDetection

# รับ path ของรูปจาก command line เช่น python fashion_image.py test.jpg
if len(sys.argv) < 2:
    print("Usage: python fashion_image.py <image_path>")
    sys.exit(1)

image_path = sys.argv[1]
image = Image.open(image_path).convert("RGB")

# โหลดโมเดล
processor = AutoImageProcessor.from_pretrained("valentinafeve/yolos-fashionpedia")
model = AutoModelForObjectDetection.from_pretrained("valentinafeve/yolos-fashionpedia")
model.eval()

# ทำการพยากรณ์
inputs = processor(images=image, return_tensors="pt")
with torch.no_grad():
    outputs = model(**inputs)

results = processor.post_process_object_detection(
    outputs, threshold=0.7, target_sizes=[(image.height, image.width)]
)[0]

# วาดกรอบรอบวัตถุ
draw = ImageDraw.Draw(image)
for box, score, label in zip(results["boxes"], results["scores"], results["labels"]):
    x1, y1, x2, y2 = box.tolist()
    name = model.config.id2label[label.item()]
    text = f"{name}: {score.item():.2f}"
    draw.rectangle([x1, y1, x2, y2], outline=(0, 255, 0), width=3)
    draw.text((x1, max(y1 - 12, 0)), text, fill=(0, 255, 0))
    print(text)

# บันทึกและเปิดดูผลลัพธ์
image.save("result.jpg")
print("Saved result.jpg")
image.show()