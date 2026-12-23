import sys, numpy as np, cv2, onnxruntime as ort
img = cv2.cvtColor(cv2.imread(sys.argv[1]), cv2.COLOR_BGR2RGB); H, W = img.shape[:2]
w, h = 924, 518   # multiples of 14
x = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
s = ort.InferenceSession('/home/claude/models/dav2s.onnx', providers=['CPUExecutionProvider'])
d = s.run(None, {s.get_inputs()[0].name: x})[0].squeeze()
lo, hi = np.percentile(d, 1), np.percentile(d, 99.5); d = np.clip((d - lo) / (hi - lo), 0, 1) ** 0.7
d8 = (d * 255).astype(np.uint8); d8 = cv2.bilateralFilter(d8, 9, 30, 9); d8 = cv2.GaussianBlur(d8, (0, 0), 1.5)
cv2.imwrite(sys.argv[2], cv2.resize(d8, (W, H), interpolation=cv2.INTER_CUBIC)); print('depth ok', d.shape)
