# Grab training video from webcam

# USAGE: python3 stream_to_mp4.py -o ~/Videos/Cups/output.mp4 -d 2

import cv2
import argparse

def open_stream(webcam,width,height):
    stream = cv2.VideoCapture(webcam)  # Initialize webcam
    if not stream.isOpened():
        print("Error: Could not open webcam.")
        exit()
    stream.set (cv2.CAP_PROP_FRAME_WIDTH, width) 
    stream.set (cv2.CAP_PROP_FRAME_HEIGHT,height)
    print (stream.get(cv2.CAP_PROP_FRAME_WIDTH),"x",stream.get(cv2.CAP_PROP_FRAME_HEIGHT))
    return(stream)

def fetch_frame(stream):
    ret, frame = stream.read()          # Capture frame
    return(ret,frame)

parser = argparse.ArgumentParser(description="""
Captures video stream and saves mp4 as OUTPUT (a full pathname)

""",
    epilog="""
Examples:
  python3 stream_to_mp4.py 
  python3 stream_to_mp4.py -W 1280 -H 720 -r 30.0 -o "$HOME/Videos/Cups/output.mp4"
 
""",
    formatter_class=argparse.RawDescriptionHelpFormatter  # Preserves line breaks
)
parser.add_argument("-W","--width",  type=int, default=640, help="defautl 640")
parser.add_argument("-H","--height", type=int, default=480, help="default 480")
parser.add_argument("-d","--device", type=int, default=2,   help="device number (default is 2)")
parser.add_argument("-o","--output", type=str, default="/dev/null", help="output name (default is /dev/null)")
parser.add_argument("-r","--rate", type=float, default=24.0, help="output frame rate (default is 24.0)")

args     = parser.parse_args()

cap      = open_stream(args.device,args.width,args.height)

#frame_width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps          = args.rate

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out    = cv2.VideoWriter(args.output, fourcc, fps, (args.width, args.height))
wb     = cv2.xphoto.createGrayworldWB()

print("Recording... Press 'q' to stop.")

while True:
    ret, frame = fetch_frame(cap)
    if not ret:
        print("Error: Failed to grab frame.")
        break
    frame = wb.balanceWhite(frame)
    out.write(frame)
    cv2.imshow('Recording', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

