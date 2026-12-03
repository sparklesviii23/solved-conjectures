import numpy as np
from lib120 import *
print("Hesse",values(hesse()), "t3",(1+4*np.cos(np.pi/9))/6)
print("record two-pair",values(np.load("record_frame.npy")))
print("reducible",values(load_json("reducible-best.json")))
print("three near-double",values(load_json("sub-Hesse-refined.json")))
