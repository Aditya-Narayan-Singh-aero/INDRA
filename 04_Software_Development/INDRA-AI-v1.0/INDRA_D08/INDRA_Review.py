"""Local review, no serial or camera access. Run from INDRA_D08 with Streamlit."""
import csv,io,zipfile
from pathlib import Path
from datetime import datetime
import streamlit as st
ROOT=Path(__file__).resolve().parent
RUNS={
'SRM · Complete':('SRM',[(12.3,83,190),(23.8,82,185),(35.3,77,228)],''),
'SRM · Interrupted':('SRM',[(12.3,83,190)],'NO SIGNAL'),
'HELLO · Complete':('HELLO',[(12.3,72,255),(23.8,69,220),(35.3,76,227),(46.8,76,227),(58.3,79,234)],''),
'INDRA · Complete':('INDRA',[(12.3,73,248),(23.8,78,237),(35.3,68,219),(46.8,82,185),(58.3,65,192)],''),
'COM8 · Startup failure':('SRM',[],'No INDRA_RX_CRC8_READY on COM8')}
def crc(v):
    for _ in range(8): v=((v<<1)^(7 if v&128 else 0))&255
    return v
def diagnose(line):
    x=line.lower()
    if 'indra_rx_crc8_ready' in x: return 'Receiver startup unconfirmed. Check the RX port assignment and reset timing. Transmission did not start.'
    if 'denied' in x or 'busy' in x: return 'Port busy or access denied. Close Serial Monitor and competing dashboards before retrying.'
    if 'cannot find' in x or 'could not open' in x: return 'Port unavailable. Check the assigned COM number before retrying.'
    if 'no signal' in x: return 'Optical transitions stopped. The valid prefix remains visible. A fresh transmission is required.'
    if 'crc' in x or 'frame error' in x: return 'Rejected frame. Only validated bytes count toward the message.'
    return 'Unknown status. Keep the original diagnostic line for review.'
def verdict(msg,rows,stop):
    if any(crc(v)!=c for _,v,c in rows):return 'CRC ERROR'
    if stop:return stop
    return 'PASS' if bytes(v for _,v,_ in rows)==msg.encode() else 'INCOMPLETE OR MISMATCH'
def archive():
    z=io.BytesIO()
    with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as out:
        for f in ROOT.rglob('*'):
            if f.is_file() and f.suffix.lower() in ('.ino','.py','.txt','.md') and not any(p.startswith('.') or p in ('venv','venv_win','__pycache__') for p in f.relative_to(ROOT).parts):
                out.write(f,'INDRA_D08/'+f.relative_to(ROOT).as_posix())
        for name in ('INDRA_USB_Camera.py','INDRA_LDR_DryRun_v2.py'):
            f=ROOT.parent/name
            if f.is_file():out.write(f,name)
    return z.getvalue()
def main():
    st.set_page_config(page_title='INDRA | Link review',layout='wide')
    st.markdown("""<style>.stApp{background:#081421;color:#e5eff7}.block-container{max-width:1160px;padding-top:4rem}
    .eyebrow{letter-spacing:3px;font: bold 13px monospace;color:#5ee4ce}
    .readout{border:1px solid #275265;background:#0e2536;padding:23px;border-radius:14px;color:#afc9d5}
    .word{color:#71f5d3;font:bold 52px monospace;letter-spacing:5px;margin:10px 0}
    .stApp h1,.stApp h3,.stApp label p{color:#e5eff7!important}
    </style>""",unsafe_allow_html=True)
    st.markdown('<div class="eyebrow">I.N.D.R.A.   /   08   •   OFFLINE REPLAY</div>',unsafe_allow_html=True)
    st.title('Optical link review')
    st.markdown('2 January 2027  ·  Recorded bench results  ·  No hardware access')
    a,b=st.columns([2,3],gap='large')
    with a:
        name=st.radio('Recorded trial',list(RUNS))
        msg,frames,stop=RUNS[name]
        st.write('Submitted message  ·  **'+msg+'**')
        go=st.button('Replay trial',type='primary')
        st.write('Accelerated playback. Times in the table come from the original run.')
    with b:
        def show(n):
            rows=frames[:n]
            text=''.join(chr(v) for _,v,c in rows if crc(v)==c)
            card.markdown(f'<div class="readout">RECEIVER   /   {len(text)} of {len(msg)} bytes<div class="word">{text or "—"}</div>LED → LDR &nbsp; · &nbsp; CRC-8 per byte</div>',unsafe_allow_html=True)
            bar.progress(len(text)/len(msg))
            if rows:table.table([{'Time':f'{t:.1f} s','Letter':chr(v),'ASCII':v,'Bits':format(v,'08b'),'CRC-8':c,'Check':'OK' if crc(v)==c else 'FAIL'} for t,v,c in rows])
        card,bar,result,table=[st.empty() for _ in range(4)]
        if go:
            import time
            show(0)
            for i in range(1,len(frames)+1):
                time.sleep(.5)
                show(i)
            status=verdict(msg,frames,stop)
            buf=io.StringIO()
            w=csv.writer(buf)
            w.writerow(['mode','trial','outcome','frame','original_seconds','ascii','crc8','check'])
            if not frames:w.writerow(['offline replay',name,status,'','','','','NOT SENT'])
            for i,(t,v,c) in enumerate(frames,1):w.writerow(['offline replay',name,status,i,t,v,c,'OK' if crc(v)==c else 'FAIL'])
            filename='replay_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f')+'.csv'
            path=ROOT/'review_logs'/filename
            try:
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(buf.getvalue().encode())
                saved=True
            except OSError:saved=False
            st.session_state.last=(name,filename,buf.getvalue(),saved)
        last=st.session_state.get('last')
        if last and last[0]==name:
            show(len(frames))
            status=verdict(msg,frames,stop)
            if status=='PASS':result.success('Replay passed · All characters match.')
            else:result.warning('Recorded stop · '+status+' — '+diagnose(status))
            st.write('Saved in review_logs' if last[3] else 'Automatic save unavailable. Download below.')
            st.download_button('Download replay CSV',last[2],last[1],'text/csv')
        else:show(0)
    st.divider()
    with st.expander('Troubleshoot a serial error'):
        line=st.text_input('Paste a diagnostic line',value=RUNS[list(RUNS)[-1]][2])
        st.info(diagnose(line))
    with st.expander('Local source backup'):
        st.write('Includes Python, Arduino, Markdown and text files under INDRA_D08 plus the two parent camera scripts if present. Check the archive before sharing. No logs, videos or installed packages.')
        if st.button('Prepare backup'):
            st.session_state.backup=archive()
        if 'backup' in st.session_state:st.download_button('Download source ZIP',st.session_state.backup,'INDRA_D08_sources.zip','application/zip')
if __name__=='__main__':main()
