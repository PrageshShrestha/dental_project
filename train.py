from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO("yolo12m.yaml")

    # model.train(data="./data.yaml", epochs=100, batch=4, imgsz=1280, device='cuda', workers=6, optimizer='SGD', lr0=0.01, patience=50, momentum=0.937, weight_decay=0.0005)
    model.train(data="./data.yaml", epochs=100, batch=4, imgsz=640, device='cuda')
