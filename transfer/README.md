# Files moved from the cloud session

- `voice-C-reference.wav` and `narrate_c.py`: the voice C narrator (VoxCPM2 clones from the wav; 50 steps, cfg 1.3, no speed-up). Put the wav in `projects/narrator-vox/reference-v2.wav` and the script in `tools/`.
- `backup.tgz.part00`, `part01` and the rest: projects/house-3d, projects/house-grows, projects/narrator-vox, FINAL VIDEOS and kit.config.json. Rejoin and unpack them from the repo root:

```
cat transfer/backup.tgz.part* > backup.tgz && tar -xzf backup.tgz && rm backup.tgz
```
