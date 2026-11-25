# app=0103CFBP variant=实时优化应用工程20260920102310749 script=q1
# sha256=038c41976199e01a3ea064295880f853fd9689e6fa38c066d41d3f44666635c8

if q1==0:
  q1 = 1
else:
  q1=q1
if coal1 > 9:
  q_m1 = steam1/(coal1+0.000001)
  alpha1 = 1-0.5**(ts/7200)
  qm1 = (1-alpha1)*qm1+alpha1*q_m1
else:
    q_m1=0
if m1 > (int(180/(ts+0.000001))+1) and q_m1 != 0:
  qm2 = qm1
  q1=qm2/7.85
  m1=1
else: 
    m1 = m1 + 1