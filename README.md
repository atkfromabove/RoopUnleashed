# roop-unleashed

[Changelog](#changelog) • [Usage](#usage) • [Wiki](https://github.com/C0untFloyd/roop-unleashed/wiki)


Uncensored Deepfakes for images and videos without training and an easy-to-use GUI.


![Screen](https://github.com/C0untFloyd/roop-unleashed/assets/131583554/6ee6860d-efbe-4337-8c62-a67598863637)

### Features

- Updated the packages required to run this application
- Platform-independant Browser GUI
- Selection of multiple input/output faces in one go
- Many different swapping modes, first detected, face selections, by gender
- Batch processing of images/videos
- Masking of face occluders using text prompts
- Optional Face Restoration using different enhancers
- Preview swapping from different video frames
- Live Fake Cam using your webcam
- Extras Tab for cutting videos etc.
- Settings - storing configuration for next session
- Theme Support

and lots more...


## Disclaimer

This project is for technical and academic use only.
Users of this software are expected to use this software responsibly while abiding the local law. If a face of a real person is being used, users are suggested to get consent from the concerned person and clearly mention that it is a deepfake when posting content online. Developers of this software will not be responsible for actions of end-users.
**Please do not apply it to illegal and unethical scenarios.**

In the event of violation of the legal and ethical requirements of the user's country or region, this code repository is exempt from liability

### Installation

Please refer to the Wiki.

Requirements: Python 3.12 or newer. On Windows/Linux, Torch and ONNX Runtime are built for CUDA 13 (NVIDIA cards). Macs need Apple silicon and macOS 15 or newer.

When installing the requirements manually on Windows/Linux, replace the CPU build of ONNX Runtime (a dependency of insightface) with the GPU build afterwards. The Windows installer and the Colab do this by themselves.

```
pip install -r requirements.txt
pip uninstall -y onnxruntime onnxruntime-gpu
pip install --no-deps -r requirements.txt
```




### Usage

- Windows: run the `windows_run.bat` from the Installer.
- Linux: `python run.py`

<a target="_blank" href="https://colab.research.google.com/github/C0untFloyd/roop-unleashed/blob/main/roop-unleashed.ipynb">
  <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/>
</a>
  

Additional commandline arguments are currently unsupported and settings should be done via the UI.

> Note: When you run this program for the first time, it will download some models roughly ~2Gb in size.




### Changelog

**07.12.2026** Package update

- Updated all packages to their current versions: Gradio 6.33, numpy 2.5, OpenCV 5.1, InsightFace 2.1, Torch 2.15, ONNX Runtime 1.32
- Needs Python 3.12 or newer, the Windows installer creates its environment with Python 3.12
- Torch and ONNX Runtime use CUDA 13 instead of CUDA 11.8
- Macs need Apple silicon and macOS 15 or newer, the current Torch and ONNX Runtime are not available for Intel Macs anymore
- Files can be added to and removed from the source/target file lists without clearing them first
- Live Cam preview is sent inside the page instead of as image files
- Fixed a crash on Python 3.12 when Codeformer or Restoreformer++ ran on more than one thread (videos): each call now has its own ONNX input binding
- Bugfix: DMDNet could not be loaded on computers without an NVIDIA card (CPU, Apple silicon)
- Bugfix: Extras 'Extract frames' always ended with an error
- Bugfix: Extras 'Join videos' with re-encode never created a file. File names with spaces and videos without sound can be joined too
- Bugfix: 'Use OS temp folder' stopped the program at start on macOS and Linux. There it uses a 'roop-unleashed' folder inside the system's temp folder
- Bugfix: error messages which were never displayed ('No Target Face selected!', failed cut/join/extract in Extras)
- Bugfix: extracting frames failed with current ffmpeg versions, which don't know the '-vsync' option anymore
- Bugfix: Start button stayed grey after Stop or after an error, after an error the previews stayed switched off as well


**10.03.2024** v3.5.5

- Bugfix: Installer Path Env
- Bugfix: file attributes
- Video processing checks for presence of ffmpeg and displays warning if not found
- Removed gender + age detection to speed up processing. Option removed from UI
- Replaced restoreformer with restoreformer++
- Live Cam recoded to run separate from virtual cam and without blocking controls
- Swapping with only 1 target face allows selecting from several input faces



**08.01.2024** v3.5.0

- Bugfix: wrong access options when creating folders
- New auto rotation of horizontal faces, fixing bad landmark positions (expanded on ![PR 364](https://github.com/C0untFloyd/roop-unleashed/pull/364))
- Simple VR Option for stereo Images/Movies, best used in selected face mode
- Added RestoreFormer Enhancer - https://github.com/wzhouxiff/RestoreFormer
- Bumped up package versions for onnx/Torch etc.   


**16.10.2023** v3.3.4

**11.8.2023** v2.7.0

Initial Gradio Version - old TkInter Version now deprecated

- Re-added unified padding to face enhancers
- Fixed DMDNet for all resolutions
- Selecting target face now automatically switches swapping mode to selected
- GPU providers are correctly set using the GUI (needs restart currently)
- Local output folder can be opened from page
- Unfinished extras functions disabled for now
- Installer checks out specific commit, allowing to go back to first install
- Updated readme for new gradio version
- Updated Colab


# Acknowledgements

Lots of ideas, code or pre-trained models used from the following projects:

https://github.com/deepinsight/insightface<br />
https://github.com/s0md3v/roop<br />
https://github.com/AUTOMATIC1111/stable-diffusion-webui<br /> 
https://github.com/Hillobar/Rope<br />
https://github.com/janvarev/chain-img-processor<br />
https://github.com/TencentARC/GFPGAN<br />   
https://github.com/kadirnar/codeformer-pip<br />
https://github.com/csxmli2016/DMDNet<br />
<br />
<br />
Thanks to all developers!

# RoopUnleashed
