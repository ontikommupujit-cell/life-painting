import os, subprocess, sys, threading, time
HERE=os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable,'-m','pip','install','-q','--disable-pip-version-check','-r',os.path.join(HERE,'requriments.txt')])
import cv2
import numpy as np
import onnxtime
HALF,PAINT_SIZE,FONT_WHITE=(320,240),180,cv2.FONT_HERSHEY_SIMPLEX,(255,255,255)
PAINTINGS=np.load(os.path.join(HERE,'style_vectors.npz'))
STYLES=['candy','mosaic','udnie','rain princess']+list(PAINTINGS.files)+["rules filter(no AI)"]