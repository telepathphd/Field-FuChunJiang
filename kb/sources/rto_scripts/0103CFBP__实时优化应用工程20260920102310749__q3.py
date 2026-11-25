# app=0103CFBP variant=实时优化应用工程20260920102310749 script=q3
# sha256=3e14ef31513545317c1fdf397d1acd9fea7628189e3050535b15f1328d95754a

if q3==0:
  q3 = 1
else:
  q3=q3
if coal3 > 9:
    q_m3 = steam3/(coal3+0.00001)
    alpha3 = 1-0.5**(ts/7200)
    qm3 = (1-alpha3)*qm3+alpha3*q_m3
else:
   q_m3=0
if m3 > (int(180/(ts+0.00001))+1) and q_m3 != 0:
   qm4=qm3
   q3=qm4/8.2
   m3 = 1
else: 
    m3 = m3 + 1