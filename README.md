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




### Code changes for the package update

The update of 07.12.2026 moved every package in `requirements.txt` to its current version. This is what had to change in the code so the program runs on them. Bug fixes which have nothing to do with the packages are listed in the [Changelog](#changelog).

| Package | Before | Now |
|---|---|---|
| numpy | 1.26.2 | 2.5.5 |
| gradio | 3.44.2 | 6.33.0 |
| opencv-python | 4.8.1.78 | 5.1.0.95 |
| onnx | 1.15.0 | 1.23.2 |
| insightface | 0.7.3 | 2.1 |
| scikit-image | not listed, came with insightface | 0.26.0 |
| psutil | 5.9.6 | 7.2.2 |
| torch | 2.1.2 (CUDA 11.8) | 2.15.0 (CUDA 13.2) |
| torchvision | 0.16.2 | 0.29.2 |
| onnxruntime, onnxruntime-gpu | 1.16.3 | 1.32.0 |
| onnxruntime-silicon | 1.13.1 | removed |
| tqdm | 4.66.1 | 4.70.1 |

**Python, CUDA and installation**

- numpy 2.5 and scipy 1.18 are not available for Python older than 3.12. The check at program start (`roop/core.py`) and the Windows installer (`installer/installer.py`) ask for Python 3.12 or newer, and `installer/windows_run.bat` creates its environment with Python 3.12 instead of 3.10.
- Torch is installed from the CUDA 13.2 index (`cu132`) instead of the CUDA 11.8 one. On Linux the CUDA libraries come as pip packages together with Torch, so the Colab notebook no longer installs a CUDA toolkit.
- InsightFace 2.1 installs the CPU build of ONNX Runtime, which must not stay installed next to `onnxruntime-gpu`. The Windows installer and the Colab notebook remove both and install the GPU build again. For a manual installation the commands are under [Installation](#installation).
- On a Mac the normal `onnxruntime` package is used, which supports Apple silicon (CoreML) by itself now. `onnxruntime-silicon` and the line for Intel Macs were removed.

**Gradio 3.44 → 6.33** (most of the work, in `ui/main.py` and all five tabs in `ui/tabs`)

- `theme` and `css` are given to `launch()` instead of `gr.Blocks()`.
- `gr.Box` no longer exists, `gr.Group` takes its place.
- `gr.Button.update()`, `gr.Slider.update()` and the like no longer exist, they all became `gr.update()`.
- Uploaded files arrive as their path instead of a file object, so every `file.name` became `file`. The list of result files is filled with paths too.
- A file list now lets you add, remove and reorder single files, and Gradio sends the complete list after every change. The program remembers which files it has seen and only reads the faces of new ones. The target list is rebuilt to match and keeps the frame range and fps already set for a file.
- Gradio 6 only shows files from its temp folder or the working directory. 'Add local files from' therefore copies the files of the folder into the temp folder first, which Gradio 3 did by itself (`copy_files_to_temp_folder()` in `roop/utilities.py`). Large videos take a moment and disk space.
- Gradio 3 opened the large preview of a face gallery on its first face and reported that face as selected. Gradio 6 does neither, so every update of a gallery sets the selected face (`gallery_update()` in `ui/globals.py`), and the swap preview is refreshed after the source files change.
- A slider's maximum has to be above its minimum. Without a video the frame slider is switched off with a range of 0 to 1 instead of 0 to 0.
- Gradio 6 finds the running event through context variables, which a new thread doesn't have. The worker threads are started inside a copy of the context, so they can still update the progress bar (`roop/ProcessMgr.py`).
- A message (`gr.Info`) only reaches the browser from an event which runs through the queue, so Stop on the Face Swap tab does that now.
- Every picture given to a `gr.Image` is saved as a file in the temp folder, which would be one file per camera frame. The Live Cam preview is a `gr.HTML` now and gets the frames inside the page, and only when the camera delivered a new one.
- 'Clean temp folder' returned values without having outputs, which Gradio 6 warns about.

**OpenCV 4.8 → 5.1**

- For a file it can't open, OpenCV 5 reports -1 frames instead of 0. `roop/capturer.py` turns that into the 0 the rest of the program expects.

**scikit-image 0.26**

- `SimilarityTransform().estimate()` is deprecated. The face alignment in `roop/face_util.py` uses `SimilarityTransform.from_estimate()`, which gives the same result. The package is listed in `requirements.txt` now, because the new call needs this version.

**setuptools**

- `pkg_resources` is no longer part of setuptools. `clip/clip.py` got the `packaging` library through it and imports it directly now.

**ONNX Runtime with more than one thread**

- Codeformer and Restoreformer++ shared one input/output binding between all worker threads. With a video on more than one thread that mixed up their inputs and crashed the program (seen on Python 3.12 with ONNX Runtime 1.32, the old versions were not tried). Each call creates its own binding now, as GFPGAN and GPEN already did.

**ffmpeg** (not a Python package, but the same kind of change)

- Current ffmpeg (seen with 9.0) no longer has the `-vsync` option, which the program used to extract frames. `roop/util_ffmpeg.py` looks into ffmpeg's help and uses `-fps_mode passthrough` where it exists (ffmpeg 5.1 and newer) and `-vsync 0` otherwise.

**No changes needed**

- numpy 2.5, InsightFace 2.1, Torch 2.15, torchvision 0.29, onnx 1.23, psutil 7.2 and tqdm 4.70: everything the program uses of them still works as before.

**How it was checked**

- On a Mac with Apple silicon (Python 3.12, CPU and CoreML) with the real models: picture and video swaps, every enhancer, text masks, face sets, and cutting, joining and extracting frames in Extras.
- Not tested: an NVIDIA card, Windows and its installer, Linux, the Colab notebook, a webcam or virtual camera, ffmpeg 5.0 and older, Extras 'Create video/gif from images'.



### Changelog

**07.12.2026** Package update

- Updated all packages to their current versions: Gradio 6.33, numpy 2.5, OpenCV 5.1, InsightFace 2.1, Torch 2.15, ONNX Runtime 1.32. What changed in the code for them is listed under [Code changes for the package update](#code-changes-for-the-package-update)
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
