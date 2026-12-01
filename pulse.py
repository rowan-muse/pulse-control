#!/usr/bin/env python3
# 4 s busy-loop timing test. Records every gap >20 us between consecutive clock reads,
# bins gap start times at 0.5 ms, and looks for a periodic comb (e.g. 100 Hz) with an FFT.
# Prints one tab-separated line: utc_time gaps_per_s lost_pct max_gap_us strength_100hz strongest_hz
import time, numpy as np
T=4.0; t0=time.perf_counter_ns(); prev=t0; end=t0+int(T*1e9); st=[]; gl=[]
while True:
    now=time.perf_counter_ns(); g=now-prev
    if g>20000: st.append(prev/1e9); gl.append(g/1e3)
    prev=now
    if now>end: break
st=np.array(st); gl=np.array(gl)
b=np.histogram(st-t0/1e9,bins=np.arange(0,T,0.0005))[0].astype(float); b-=b.mean()
F=np.abs(np.fft.rfft(b)); f=np.fft.rfftfreq(len(b),0.0005); med=np.median(F[(f>0.5)&(f<900)])
s100=max(F[np.abs(f-100)<0.6])/med
top=f[(f>0.5)&(f<900)][np.argmax(F[(f>0.5)&(f<900)])]
print("%s\t%.0f\t%.2f\t%.0f\t%.1f\t%.1f"%(time.strftime("%F %T",time.gmtime()),len(gl)/T,gl.sum()/1e6/T*100,gl.max() if len(gl) else 0,s100,top))
