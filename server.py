from flask import Flask, render_template, request, send_from_directory
from werkzeug.utils import secure_filename
from ultralytics import YOLO

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/uploads/<path:filename>')
def serve_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    
    file_path = f"./uploads/{secure_filename(file.filename)}"
    file.save(file_path)
    
    model = YOLO('./runs/detect/train2/weights/best.pt')
    
    results = model.predict(file_path)
    
    result = results[0]
    
    detections = []
    boxes = result.boxes
    
    if boxes is not None:
        for box in boxes:
            # should_skip = False
            
            # for detection in detections:
            #     if (detection['class_id'] == box.cls[0]):
            #         if (detection['confidence'] >= box.conf[0]):
            #             should_skip = True
            
            # if should_skip:
            #     continue
            
            detections.append({
                "class_id": int(box.cls[0]),
                "class_name": result.names[int(box.cls[0])],
                "confidence": float(box.conf[0]),
                "bbox": box.xywh[0].tolist(),
            })
    
    
    upload_path = f"http://127.0.0.1:5000/{file_path.split('/', 1)[1]}"
    
    response = {
        "image_path": upload_path,
        "image_shape": result.orig_shape,
        "detections": detections,
        "speed": result.speed,
    }
    
    return {
        "status": 'success',
        "note": "The bounding box (bbox) is in format [x_center, y_center, width, height]",
        "results": response
    }
    