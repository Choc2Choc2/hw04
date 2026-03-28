import wave
import struct

def convert_wav(input_path, output_path, target_rate=16000):
    with wave.open(input_path, "rb") as wf:
        params = wf.getparams()
        n_channels, sampwidth, framerate, n_frames = params[:4]
        frames = wf.readframes(n_frames)
        samples = struct.unpack(f"{n_channels*n_frames}h", frames)
        mono_samples = samples[::n_channels]

        if framerate == 48000:
            resampled = mono_samples[::3]
        elif framerate == 44100:
            resampled = mono_samples[::2]
        else:
            resampled = mono_samples

    with wave.open(output_path, "wb") as out_wf:
        out_wf.setparams((1, sampwidth, target_rate, len(resampled), "NONE", "not compressed"))
        out_wf.writeframes(struct.pack(f"{len(resampled)}h", *resampled))

if __name__ == "__main__":
    convert_wav("test_audio.wav", "converted.wav")
    print("✅ 转换成功！生成 converted.wav")
