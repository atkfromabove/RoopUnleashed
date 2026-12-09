import gradio as gr

ui_restart_server = False

SELECTION_FACES_DATA = None
ui_SELECTED_INPUT_FACE_INDEX = 0

ui_selected_enhancer = None
ui_blend_ratio = None
ui_input_thumbs = []
ui_target_thumbs = []

ui_live_cam_active = False
ui_camera_frame = None


def gallery_update(thumbs, selected_index=0):
    """Update for a face gallery: shows thumbs with the image at selected_index as the selected one.

    Gradio 3 opened the preview of a gallery made with preview=True and selected its first
    image as soon as the gallery got images. Gradio 6 only does that for images the gallery
    is created with, so the selected image is set here, which opens the preview as well.
    """
    if thumbs is None or len(thumbs) < 1:
        return gr.update(value=thumbs, selected_index=None)
    return gr.update(value=thumbs, selected_index=max(0, min(selected_index, len(thumbs) - 1)))
