import wave
import json
from vosk import Model, KaldiRecognizer
import os

model_path = "./model"
if not os.path.exists(model_path):
    print("模型文件夹不存在")
    exit()

model = Model(model_path)
wf = wave.open("test_audio.wav", "rb")
rec = KaldiRecognizer(model, wf.getframerate())
rec.SetWords(True)

while True:
    data = wf.readframes(4000)
    if len(data) == 0:
        break
    rec.AcceptWaveform(data)

result = json.loads(rec.FinalResult())
print("✅ 开始识别...")
print("🎉 识别完成！")
print("文本：", result["text"])