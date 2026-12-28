def clamp(value, low, high):
    return max(low, min(high, int(round(value))))

def target_to_angles(center, frame_size, pan_center=90, tilt_center=90,
                     pan_gain=0.55, tilt_gain=0.45,
                     pan_min=0, pan_max=180, tilt_min=0, tilt_max=180,
                     pan_inverted=False, tilt_inverted=False):
    """Map target image center to servo angles. Gains are degrees per pixel."""
    cx, cy = center
    width, height = frame_size
    dx = cx - width / 2
    dy = cy - height / 2
    pan_sign = -1 if pan_inverted else 1
    tilt_sign = -1 if tilt_inverted else 1
    pan = clamp(pan_center + pan_sign * dx * pan_gain, pan_min, pan_max)
    tilt = clamp(tilt_center + tilt_sign * dy * tilt_gain, tilt_min, tilt_max)
    return pan, tilt
