# Developed by Melivn Antony
import numpy as np
import cv2
import sys
import os

def process(image):
    height, width = image.shape[:2]
    image_g = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
    
    threshold_low = 50
    threshold_high = 200
    image_canny = cv2.Canny(image_g, threshold_low, threshold_high)
    
    # Dynamic ROI proportional to frame size
    # Typically, the bottom of the frame is the road, tapering towards the middle
    vertices = np.array([[
        (int(0.1 * width), height), 
        (int(0.45 * width), int(0.6 * height)), 
        (int(0.55 * width), int(0.6 * height)), 
        (int(0.9 * width), height)
    ]], dtype=np.int32)
    
    cropped_image = region_of_interest(image_canny, vertices)
    
    rho = 2           
    theta = np.pi/180   
    threshold = 10   
    min_line_len = 20
    max_line_gap = 20   

    lines = cv2.HoughLinesP(cropped_image, rho, theta, threshold, np.array([]), minLineLength=min_line_len, maxLineGap=max_line_gap)
    line_image = draw_the_lines(image, lines)
    return line_image

def region_of_interest(img, vertices):
    mask = np.zeros_like(img)   
    cv2.fillPoly(mask, [vertices], 255) # vertices needs to be in a list for fillPoly
    masked_image = cv2.bitwise_and(img, mask)
    return masked_image

def draw_the_lines(img, lines):
    if lines is not None:
        img = np.copy(img)
        line_image = np.zeros((img.shape[0], img.shape[1], 3), dtype=np.uint8)
    
        for line in lines:
            for x1, y1, x2, y2 in line:      
                cv2.line(line_image, (x1, y1), (x2, y2), (0, 255, 0), 10)
    
        α = 1
        β = 1
        γ = 0    
        img = cv2.addWeighted(img, α, line_image, β, γ)
    return img

video_file = 'WhatsApp Video 2026-03-01 at 9.24.52 PM.mp4'
if not os.path.exists(video_file):
    print(f"Error: {video_file} not found")
    sys.exit(1)

cap = cv2.VideoCapture(video_file)
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
   
size = (frame_width, frame_height)
output_path = './lines_whatsapp.avi'
result = cv2.VideoWriter(output_path, 
                         cv2.VideoWriter_fourcc(*'MJPG'),
                         20, size)

print(f"Processing {video_file} ({size[0]}x{size[1]})...")
frames_processed = 0
while cap.isOpened():
    ret, frame = cap.read()
    if ret:
        processed_frame = process(frame)
        result.write(processed_frame)
        
        # Display the real-time detection window
        cv2.imshow('Lane Detection Real-Time', processed_frame)
        
        # 'q' to quit early
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Quitting...")
            break
            
        frames_processed += 1
        if frames_processed % 100 == 0:
            print(f"Processed {frames_processed} frames...")
    else:
        break

cap.release()
result.release()
print(f"Finished! Saved to {output_path}")
