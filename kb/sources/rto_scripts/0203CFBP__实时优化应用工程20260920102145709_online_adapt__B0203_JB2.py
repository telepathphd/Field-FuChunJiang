# app=0203CFBP variant=实时优化应用工程20260920102145709_online_adapt script=B0203_JB2
# sha256=68501c5ae413b2a497aa468e2e29412bc63e43a6849c877463c2914cb40108e9

# P2 · 省煤带 + 分炉 8h 偏置
#   入：x13, x33, steam1, steam3, ts
#   态：b1, m1, b3, m3（内部属性；m1 m3 初值 0）
#   出（全部 mode=输出，分别绑 RTO 搜索限）：
#     steamt_lo → total_steam_flow 搜索下限（原 steamtlow）
#     steamt_hi → total_steam_flow 搜索上限（原 steamtup）
#     steam1_lo → B01_steam_flow 搜索下限
#     steam1_hi → B01_steam_flow 搜索上限
#     steam3_lo → B03_steam_flow 搜索下限
#     steam3_hi → B03_steam_flow 搜索上限

# --- 分炉偏置 EWMA（τ=8h = 28800 s；ts≈90 → α≈0.0031）---
e1 = x13 - steam1
if m1 < 1:
  b1 = e1
  m1 = 1
a1_8h = 1 - 0.5**((ts + 0.00000001) / 28800)
b1 = (1 - a1_8h) * b1 + a1_8h * e1

e3 = x33 - steam3
if m3 < 1:
  b3 = e3
  m3 = 1
a3_8h = 1 - 0.5**((ts + 0.00000001) / 28800)
b3 = (1 - a3_8h) * b3 + a3_8h * e3

# --- 六路搜索限（δ=1%）---
pv_tot = steam1 + steam3
b_tot = b1 + b3

steamt_lo = pv_tot + b_tot
steamt_hi = steamt_lo + 15

steam1_lo = steam1 * 0.98 + b1
steam1_hi = steam1 * 1.02 + b1

steam3_lo = steam3 * 0.98 + b3
steam3_hi = steam3 * 1.02 + b3