"""INDRA Day 7: camera-only tape/receiver tracking, click-calibrated.
No serial, actuators, saved pictures, network or config changes. Coordinates
are for the resized preview only. Scores measure appearance, not accuracy.
"""
import csv
from datetime import datetime
from pathlib import Path
from time import monotonic
import cv2 as cv
import numpy as np

TITLE = 'INDRA | LDR dry run v2'
W,H = 960,540
PHASES = [(4,'STILL','Hold still'), (12,'MOVE','Move slowly left and right'),
          (14,'REMOVE','Take board FULLY out now'), (17,'HIDE','Keep board out'),
          (19,'REPLACE','Bring board back now'), (24,'RETURN','Hold still in view')]

def features(frame):
    b,g,r = cv.split(frame)
    red=cv.subtract(r,cv.max(g,b))
    gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    return cv.GaussianBlur(red,(3,3),0),cv.GaussianBlur(gray,(3,3),0)

def corr(a,b):
    x=a.astype(np.float32)
    y=b.astype(np.float32)
    x-=x.mean()
    y-=y.mean()
    return float(np.sum(x*y)/max(1.,float(np.sqrt(np.sum(x*x)*np.sum(y*y)))))

class Tracker:
    def __init__(self,frame,x,y):
        if min(x,y,W-x,H-y)<62:
            raise ValueError('Centre board and retry')
        red,gray=features(frame[y-62:y+62,x-62:x+62])
        patch=red[22:102,22:102]
        if not .045 < np.mean(patch>22)<.8 or patch.std()<8:
            raise ValueError('Need tape and board around sensor')
        self.tiles=[]
        for angle in (0,-13,13):
            for size in (80,68,92):
                transform=cv.getRotationMatrix2D((62,62),angle,size/80.)
                transform[:,2]+=size/2-62
                a,b=[cv.warpAffine(p,transform,(size,size)) for p in (red,gray)]
                self.tiles.append((cv.resize(a,(size//2,size//2),interpolation=cv.INTER_AREA),a,b))
        self.last=(x,y)
        self.seen=0.
        self.pending=None

    def locate(self,frame,t):
        red,gray=features(frame)
        local=self.last is not None and t-self.seen<.35
        if local:
            x,y=self.last
            radius=int(85+min(130,420*(t-self.seen)))
            left,top=max(0,x-radius),max(0,y-radius)
            view=red[top:y+radius,left:x+radius]
        else:
            left=top=0
            view=red
        small=cv.resize(view,(view.shape[1]//2,view.shape[0]//2),interpolation=cv.INTER_AREA)
        candidates=[]
        for tiny,a,b in self.tiles:
            n=len(a)
            scores=cv.matchTemplate(small,tiny,cv.TM_CCOEFF_NORMED)
            for _ in range(3):
                _,peak,_,(u,v)=cv.minMaxLoc(scores)
                if peak<.47:
                    break
                pad=n//5
                scores[max(0,v-pad):v+pad+1,max(0,u-pad):u+pad+1]=-1
                i,j=left+2*u,top+2*v
                block=red[j:j+n,i:i+n]
                if block.std()<6 or np.mean(block>20)<.035:
                    continue
                # Require agreement in tape colour and breadboard brightness.
                colour=corr(a,block)
                detail=corr(b,gray[j:j+n,i:i+n])
                if colour<.46 or detail<.23:
                    continue
                score=.62*colour+.38*detail
                p=(i+n//2,j+n//2)
                dist=float(np.hypot(p[0]-x,p[1]-y)) if local else 0
                if local and dist>32+500*(t-self.seen):
                    continue
                candidates.append((score-.001*dist,score,p))
        if not candidates:
            self.pending=None
            return None,0.,'NO_PATTERN'
        rank,score,p=max(candidates)
        other=max((r for r,_,q in candidates if np.hypot(p[0]-q[0],p[1]-q[1])>30),default=-1)
        if score<(.56 if local else .66) or rank-other<.045:
            self.pending=None
            return None,score,'WEAK' if rank-other>=.045 else 'AMBIGUOUS'
        if not local:
            prev=self.pending
            self.pending=(p,t)
            if prev is None or t-prev[1]>.45 or np.hypot(p[0]-prev[0][0],p[1]-prev[0][1])>40:
                return None,score,'CONFIRMING'
        self.pending=None
        self.last,self.seen=p,t
        return p,score,'MATCH'

def main():
    cap=cv.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit('Close Windows Camera and other webcam apps, then retry.')
    cap.set(cv.CAP_PROP_FRAME_WIDTH,1280)
    cap.set(cv.CAP_PROP_FRAME_HEIGHT,720)
    clicked=[]
    frozen=tracker=None
    note='Hold receiver upright | SPACE freezes image | Q exits'
    path=Path(__file__).resolve().with_name(datetime.now().strftime('INDRA_D07_LDR_v2_%Y%m%d_%H%M%S_%f.csv'))
    counts={}
    try:
        cv.namedWindow(TITLE,cv.WINDOW_AUTOSIZE)
        def mouse(event,x,y,flags,param):
            if event==cv.EVENT_LBUTTONDOWN and frozen is not None:
                clicked.append((x,y))
        cv.setMouseCallback(TITLE,mouse)
        with path.open('x',newline='') as out:
            log=csv.writer(out)
            log.writerow(['elapsed_s','phase','match','x_960','y_540','similarity','reason'])
            while True:
                ok,raw=cap.read()
                if not ok:
                    print('Camera stopped')
                    break
                frame=cv.resize(raw,(W,H),interpolation=cv.INTER_AREA)
                if frozen is not None and clicked:
                    try:
                        tracker=Tracker(frozen,*clicked.pop())
                        frozen=None
                        start=monotonic()
                    except ValueError as err:
                        note=str(err)+' | R retries'
                    clicked.clear()
                show=(frame if frozen is None else frozen).copy()
                if tracker is not None:
                    t=monotonic()-start
                    if t>=PHASES[-1][0]:
                        print('Guided test finished')
                        break
                    end,phase,action=next(p for p in PHASES if t<p[0])
                    pt,score,reason=tracker.locate(frame,t)
                    n,m=counts.get(phase,(0,0))
                    counts[phase]=(n+1,m+int(pt is not None))
                    log.writerow([round(t,3),phase,int(pt is not None),*(pt or ('','')),round(score,3),reason])
                    if pt:
                        cv.circle(show,pt,12,(0,255,120),2)
                        cv.circle(show,pt,2,(0,255,120),-1)
                    note=f"{action}  {end-t:.1f}s | {'MATCH' if pt else 'LOST'} | Q exits"
                cv.rectangle(show,(0,0),(W,40),(30,30,30),-1)
                cv.putText(show,note,(12,27),cv.FONT_HERSHEY_SIMPLEX,.65,(255,255,255),2)
                cv.imshow(TITLE,show)
                key=cv.waitKey(10)&255
                if key in (27,81,113) or cv.getWindowProperty(TITLE,cv.WND_PROP_VISIBLE)<1:
                    break
                if tracker is None:
                    if key==32 and frozen is None:
                        frozen=frame.copy()
                        note='Click the centre of the round LDR | R unfreezes'
                    if key in (82,114):
                        frozen=None
                        note='Hold still | SPACE freezes image'
    finally:
        cap.release()
        cv.destroyAllWindows()
    for phase,(n,m) in counts.items():
        if phase in ("REMOVE","REPLACE"):
            continue
        print(f'{phase}: {m}/{n} frames matched ({100*m/n:.1f}%)')
    print('Matches are estimates. Check dot placement visually. HIDE should have few matches.')
    print('CSV:',path)

if __name__=='__main__':
    main()
