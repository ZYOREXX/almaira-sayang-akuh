"""Perender bersama mulai episode 8. python3 render.py <modul> sheet out.png:kolom t1 t2 ... | full out.mp4   (jalankan dari src/ episode)"""
import sys, os, subprocess, importlib
from multiprocessing import Pool
from PIL import Image
sys.path.insert(0,os.getcwd()); M=importlib.import_module(sys.argv[1]); frame,TOTAL,W3,H3=M.frame,M.TOTAL,1080,1920; del sys.argv[1]
def one(i): return frame(i/30).tobytes()
if __name__=='__main__' and sys.argv[1]=='sheet':
    out,cols=sys.argv[2].split(':'); cols=int(cols); ts=[float(x) for x in sys.argv[3:]]
    rows=(len(ts)+cols-1)//cols; S=Image.new('RGB',(cols*364-4,rows*644-4),(20,20,20))
    for i,t in enumerate(ts): S.paste(frame(t).resize((360,640),Image.LANCZOS),((i%cols)*364,(i//cols)*644))
    S.save(out)
elif __name__=='__main__':
    N=int(round(TOTAL*30))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W3}x{H3}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf','16','-tune','animation','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',sys.argv[2]],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(one,range(N),4): p.stdin.write(b)
    p.stdin.close(); p.wait(); print(N,TOTAL)
