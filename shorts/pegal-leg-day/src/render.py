import sys
from multiprocessing import Pool
from scenes import *
def one(i): return brand(frame(i/30)).tobytes()
if sys.argv[1]=='sheet':
    ts=[float(x) for x in sys.argv[3:]]; ims=[np.pad(np.array(brand(frame(t)).resize((W,H),1)),((2,2),(2,2),(0,0))) for t in ts]; n=int(sys.argv[2].split(':')[1]); rows=[np.hstack(ims[i:i+n]+[np.zeros_like(ims[0])]*(n-len(ims[i:i+n]))) for i in range(0,len(ims),n)]; Image.fromarray(np.vstack(rows)).resize((rows[0].shape[1]*3//2,len(rows)*rows[0].shape[0]*3//2),0).save(sys.argv[2].split(':')[0])
else:
    import subprocess; N=int(TOTAL*30)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',sys.argv[2]],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(one,range(N),8): p.stdin.write(b)
    p.stdin.close(); p.wait(); print(N,TOTAL)
