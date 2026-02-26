import mss
from pathlib import Path
from PIL import Image
import numpy as np
import cv2
#with mss.mss() as sct:
 #   sct_img = sct.grab(sct.monitors[1])
  #  img = Image.new("RGB", sct_img.size)

   # pixels =zip(sct_img.raw[2::4], sct_img.raw[1::4], sct_img.raw[::6])
    #img.putdata(list(pixels))

    #img.show()

''''''

#with mss.mss() as sct:
 #   screenshot = sct.grab(sct.monitors[1])
  #  img = np.array(screenshot)
   # cv2.imshow("Tela", img)
    #cv2.waitKey(0)

with mss.mss() as sct:
    sct_img = sct.grab(sct.monitors[1])
    img = Image.frombytes(
        "RGB",
        sct_img.size,
        sct_img.rgb
    )
    img.show()
