"""Run the Day 7 V2 camera test on an explicit local camera index.
No serial, config writes, saved images or network input. Run alongside the original V2 file.
"""
import argparse
import cv2 as cv
from pathlib import Path
from datetime import datetime
import csv
from time import monotonic
from INDRA_LDR_DryRun_v2 import Tracker, PHASES, W, H

def test(index):
    cap=cv.VideoCapture(index)
    title=f'INDRA | Camera {index} | Preview only'
    try:
        if not cap.isOpened():
            raise SystemExit('Cannot open that camera. Close other camera apps and check the index.')
        cap.set(cv.CAP_PROP_FRAME_WIDTH,1280)
        cap.set(cv.CAP_PROP_FRAME_HEIGHT,720)
        clicks=[]
        def mouse(event,x,y,flags,param):
            if event==cv.EVENT_LBUTTONDOWN:
                clicks.append((x,y))
        cv.namedWindow(title,cv.WINDOW_AUTOSIZE)
        cv.setMouseCallback(title,mouse)
        frozen=tracker=None
        rows=[]
        msg='Check feed | SPACE freezes | Q exits'
        while True:
            ok,raw=cap.read()
            if not ok:
                print('No frame. Check camera and close other camera apps.')
                break
            frame=cv.resize(raw,(W,H),interpolation=cv.INTER_AREA)
            if frozen is not None and clicks:
                try:
                    tracker=Tracker(frozen,*clicks[-1])
                    frozen=None
                    start=monotonic()
                except ValueError as e:
                    msg=str(e)+' | R retries'
            clicks.clear()
            show=(frame if frozen is None else frozen).copy()
            if tracker is not None:
                t=monotonic()-start
                if t>=PHASES[-1][0]:
                    print('Guided test finished')
                    break
                end,phase,action=next(p for p in PHASES if t<p[0])
                pt,score,reason=tracker.locate(frame,t)
                rows.append([round(t,3),phase,int(pt is not None),*(pt or ('','')),round(score,3),reason])
                if pt:
                    cv.circle(show,pt,12,(0,255,120),2)
                    cv.circle(show,pt,2,(0,255,120),-1)
                msg=f'{action}  {end-t:.1f}s | {reason}'
            cv.rectangle(show,(0,0),(W,40),(30,30,30),-1)
            cv.putText(show,msg,(12,27),cv.FONT_HERSHEY_SIMPLEX,.65,(255,255,255),2)
            cv.imshow(title,show)
            key=cv.waitKey(10)&255
            if key in (27,81,113) or cv.getWindowProperty(title,cv.WND_PROP_VISIBLE)<1:
                break
            if tracker is None:
                if key==32:
                    frozen=frame.copy()
                    msg='Click centre of LDR | R unfreezes'
                elif key in (82,114):
                    frozen=None
                    msg='Check feed | SPACE freezes | Q exits'
    finally:
        cap.release()
        cv.destroyAllWindows()
    if rows:
        path=Path(__file__).resolve().with_name(datetime.now().strftime(f'INDRA_USB_cam{index}_%Y%m%d_%H%M%S_%f.csv'))
        with path.open('x',newline='',encoding='utf8') as f:
            w=csv.writer(f)
            w.writerow(['elapsed_s','phase','match','x_960','y_540','similarity','reason'])
            w.writerows(rows)
        for phase in ('STILL','MOVE','HIDE','RETURN'):
            values=[r[2] for r in rows if r[1]==phase]
            if values:
                print(f'{phase}: {sum(values)}/{len(values)} frames matched ({100*sum(values)/len(values):.1f}%)')
        print('CSV:',path)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('index',type=int,help='Local camera number, e.g. 1')
    args=parser.parse_args()
    if args.index<0:
        parser.error('Use a non-negative camera index')
    test(args.index)
