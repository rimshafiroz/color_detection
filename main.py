import numpy as np
import cv2


def get_limits(color):
    # HSV values for colors
    colors = {
        'blue': ([88, 100, 100], [140, 255, 255]),                   # Lower and upper limits for blue
        'yellow': ([20, 100, 100], [30, 255, 255]),                  # Lower and upper limits for yellow
        'green': ([40, 100, 100], [80, 255, 255]),                   # Lower and upper limits for green
    }

    color = color.lower()
    if color in colors:
        lower_limit , upper_limit = colors[color]
        lower_limit = np.array(lower_limit, dtype=np.uint8)
        upper_limit = np.array(upper_limit, dtype=np.uint8)

        return lower_limit, upper_limit
    
    else:
        return None, None


def detect_color(frame, colors):
    hsv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    detected = []

    for color_name in colors:
       lower_limit , upper_limit = get_limits(color_name)
       if lower_limit is not None and upper_limit is not None:
          mask = cv2.inRange(hsv_image, lower_limit, upper_limit)
          _, mask = cv2.threshold(mask, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
          kernel = np.ones((9 , 9), np.uint8)
          mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)


          # find contours
          contours , _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


          for cnt in contours:
             area = cv2.contourArea(cnt)
             if area>100:
                x,y,w,h = cv2.boundingRect(cnt)
                detected.append((color_name, (x, y,x+w, y+h)))

    return detected



def adjust_brightness(frame , factor=1.2):
    hsv = cv2.cvtColor(frame , cv2.COLOR_BGR2HSV)
    h , s , v = cv2.split(hsv)
    v = np.clip(v*factor , 0 , 255).astype(np.uint8)
    hsv = cv2.merge([h,s,v])
    return cv2.cvtColor(hsv , cv2.COLOR_HSV2BGR)



def main():
    cap = cv2.VideoCapture(0)


    while True:
        ret , frame = cap.read()

        if ret:
            #getting the video ready for detection
            mirror_frame = cv2.flip(frame, 1)
            brightened_frame = adjust_brightness(mirror_frame , factor=1.2)

            # detection part
            colors_to_detect = ['yellow' , 'green' , 'blue']
            detected_colors = detect_color(brightened_frame , colors_to_detect)

            for color_name , bbox in detected_colors:
                x1,y1,x2,y2 = bbox
                brightened_frame = cv2.rectangle(brightened_frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
                cv2.putText(brightened_frame, color_name.capitalize(), (x1, y1 + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1 , cv2.LINE_AA)

            cv2.putText(brightened_frame, "Press Esc key to exit" , (10 ,20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2 , cv2.LINE_AA)

            cv2.imshow('Color Detection', brightened_frame)

            key = cv2.waitKey(1) & 0xFF
            if key == 27:
                break



    cap.release()

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()