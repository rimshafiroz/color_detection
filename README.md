# Color Detection in HSV

A real-time color detection application using OpenCV and NumPy to identify and highlight yellow, green, and blue objects from a webcam feed.

## Features

- Real-time color detection for yellow, green, and blue.
- Brightness adjustment to enhance detection accuracy.
- Morphological operations to refine color masks.
- Contour detection to identify and bound detected color regions.
- Live video feed with bounding boxes and labels for detected colors.
- Simple exit mechanism via the Esc key.

## Requirements

- Python 3.x
- Webcam (default camera index 0)

### Dependencies

- opencv-python==4.6.0.66
- numpy==1.23.4
- Pillow==9.2.0

## Installation

1. Clone or download the repository.
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the script to start the color detection:

```
python main.py
```

- The application will open a window displaying the webcam feed.
- Detected colors will be highlighted with green bounding boxes and labeled.
- Press the **Esc** key to exit the application.

## How It Works

1. **Capture Frame**: Reads frames from the webcam.
2. **Preprocessing**: Mirrors the frame and adjusts brightness for better detection.
3. **Color Detection**:
   - Converts the frame to HSV color space.
   - Applies color range masks for yellow, green, and blue.
   - Uses thresholding and morphological closing to clean the masks.
   - Finds contours and filters by area to identify valid detections.
4. **Visualization**: Draws bounding boxes and labels on the frame.
5. **Display**: Shows the processed frame in a window.

## Customization

- **Colors**: Modify the `colors` dictionary in `get_limits()` to add or adjust color ranges.
- **Brightness Factor**: Change the `factor` in `adjust_brightness()` (default: 1.2).
- **Area Threshold**: Adjust the `area > 100` condition in `detect_color()` for sensitivity.
- **Kernel Size**: Change the kernel in morphological operations for mask refinement.

## License

This project is open-source. Feel free to use and modify as needed.
