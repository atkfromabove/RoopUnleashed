import base64
import cv2
import gradio as gr
import roop.globals
import ui.globals
import time


camera_frame = None

def livecam_tab():
    with gr.Tab("🎥 Live Cam"):
        with gr.Row(variant='panel'):
            gr.Markdown("""
                        This feature will allow you to use your physical webcam and apply the selected faces to the stream. 
                        You can also forward the stream to a virtual camera, which can be used in video calls or streaming software.<br />
                        Supported are: v4l2loopback (linux), OBS Virtual Camera (macOS/Windows) and unitycapture (Windows).<br />
                        **Please note:** to change the face or any other settings you need to stop and restart a running live cam.
            """)

        with gr.Row(variant='panel'):
            with gr.Column():
                bt_start = gr.Button("▶ Start", variant='primary')
            with gr.Column():
                bt_stop = gr.Button("⏹ Stop", variant='secondary', interactive=False)
            with gr.Column():
                camera_num = gr.Slider(0, 2, value=0, label="Camera Number", step=1.0, interactive=True)
                cb_obs = gr.Checkbox(label="Forward stream to virtual camera", interactive=True)
            with gr.Column():
                dd_reso = gr.Dropdown(choices=["640x480","1280x720", "1920x1080"], value="1280x720", label="Fake Camera Resolution", interactive=True)

        with gr.Row():
            # Gradio 6 saves every image given to a gr.Image as a file in the temp folder, which
            # would be one file per camera frame. The frames are sent inside the page instead.
            fake_cam_image = gr.HTML(label='Fake Camera Output', show_label=True, container=True, min_height=240)

    start_event = bt_start.click(fn=start_cam,  inputs=[cb_obs, camera_num, dd_reso, ui.globals.ui_selected_enhancer, ui.globals.ui_blend_ratio],outputs=[bt_start, bt_stop,fake_cam_image])
    bt_stop.click(fn=stop_swap, cancels=[start_event], outputs=[bt_start, bt_stop], queue=False)

    #vcam_toggle.change(fn=on_vcam_toggle, inputs=[vcam_toggle, camera_num], outputs=[cam, fake_cam_image])
    #cam.stream(on_stream_swap_cam, inputs=[cam, ui.globals.ui_selected_enhancer, ui.globals.ui_blend_ratio], outputs=[fake_cam_image], preprocess=True, postprocess=True, show_progress="hidden")

def frame_to_html(frame):
    # camera frames are BGR, which is what the JPEG encoder expects
    encoded, jpeg = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 85])
    if not encoded:
        return ''
    data = base64.b64encode(jpeg).decode('ascii')
    return f'<img src="data:image/jpeg;base64,{data}" alt="Fake Camera Output" style="display:block; max-width:100%; height:auto; margin:0 auto;">'


def wait_for_new_frame(last_frame, timeout=0.05):
    # returns the next camera frame or None if the camera delivered nothing new in time
    end_time = time.monotonic() + timeout
    while time.monotonic() < end_time:
        frame = ui.globals.ui_camera_frame
        if frame is not None and frame is not last_frame:
            return frame
        time.sleep(0.005)
    return None


def start_cam(stream_to_obs, cam, reso, enhancer, blend_ratio):
    from roop.virtualcam import start_virtual_cam

    ui.globals.ui_live_cam_active = True
    start_virtual_cam(stream_to_obs, cam, reso)
    roop.globals.selected_enhancer = enhancer
    roop.globals.blend_ratio = blend_ratio

    yield gr.update(interactive=False), gr.update(interactive=True), gr.update()
    last_frame = None
    while ui.globals.ui_live_cam_active:
        frame = wait_for_new_frame(last_frame)
        if frame is None:
            # nothing new to show, but keep yielding so that Stop can cancel this event
            yield gr.update(), gr.update(), gr.update()
            continue
        last_frame = frame
        yield gr.update(), gr.update(), frame_to_html(frame)


def stop_swap():
    from roop.virtualcam import stop_virtual_cam
    ui.globals.ui_live_cam_active = False
    stop_virtual_cam()
    return gr.update(interactive=True), gr.update(interactive=False)
    



