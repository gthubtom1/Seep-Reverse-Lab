#!/usr/bin/env python3
"""Offline helper. Uses local inputs only; does not install or access the network."""
import argparse
import json
import sys
from pathlib import Path

import math

def positive(value):
    v=float(value)
    if not math.isfinite(v) or v<=0:raise argparse.ArgumentTypeError("expected positive finite number")
    return v

def finite(value):
    v=float(value)
    if not math.isfinite(v):raise argparse.ArgumentTypeError("expected finite number")
    return v

def main():
    p=argparse.ArgumentParser(description="Map image X to CSS/viewport coordinates; no recognition or click")
    p.add_argument("--natural-width",type=positive,required=True)
    p.add_argument("--display-width",type=positive,required=True)
    p.add_argument("--image-x",type=finite,required=True)
    p.add_argument("--left",type=finite,default=0)
    p.add_argument("--dpr",type=positive,default=1)
    a=p.parse_args()
    if not 0<=a.image_x<=a.natural_width:p.error("image-x outside image width")
    local=a.image_x*a.display_width/a.natural_width
    css=local+a.left;physical=css*a.dpr
    if not all(math.isfinite(v) for v in (local,css,physical)):p.error("mapping overflow")
    print(json.dumps({"local_css_x":local,"viewport_css_x":css,"viewport_physical_x":physical,
                      "assumptions":"linear X scaling; no cropping/rotation/CSS transform or slider origin"}))
    return 0
if __name__=="__main__":
    sys.exit(main())
