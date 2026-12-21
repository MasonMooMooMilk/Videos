import sys, time, json, torch, soundfile as sf
torch.set_num_threads(4)
from voxcpm import VoxCPM
P = "/home/user/Videos/projects/narrator-vox/"; REF = P + "reference-v2.wav"
PT = json.load(open("/home/user/Videos/narrator/candidates.json"))["design_reference_text"]
text = " ".join(open(sys.argv[1]).read().split()); out = sys.argv[2]; seed = int(sys.argv[3])
m = VoxCPM.from_pretrained("/home/user/Videos/third_party/voxcpm/model", load_denoiser=False)
torch.manual_seed(seed); t = time.time()
w = m.generate(text=text, prompt_wav_path=REF, prompt_text=PT, reference_wav_path=REF, cfg_value=1.3, inference_timesteps=50)
sf.write(out, w, m.tts_model.sample_rate); print(f"{len(w)/m.tts_model.sample_rate:.1f}s in {time.time()-t:.0f}s", flush=True)
