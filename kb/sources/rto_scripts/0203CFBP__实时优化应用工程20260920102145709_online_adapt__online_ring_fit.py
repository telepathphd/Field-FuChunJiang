# app=0203CFBP variant=实时优化应用工程20260920102145709_online_adapt script=online_ring_fit
# sha256=62e96c66306a6ea0597a0c43dee07bd54b437546bacacc195addbb09642f0d54

# 自定义python函数
# 在线环形缓存 + 触发回归（原点分段线性蒸汽模型）
# 每个扫描周期执行一次。
#   init_trig=1 -> 清空环形队列，系数不动
#   fit_trig=1  -> 用当前队列回归一次；失败则系数保持上一拍
# 队列用 string 持久化，经 string<->double 转换读写。
# 过程值绑模型当前值：coal1/coal3/p2/p3/steam1/steam3
#
# B02汽 = a0 + a1*B02给煤 + a2*B02汽压 + a3*B03汽压
# B03汽 = b0 + b1*B03给煤 + b2*B02汽压 + b3*B03汽压

EPS = 0.00000001
RIDGE = 0.0001
MAD_K = 3.0
MIN_COAL_GAIN = 0.2


def to_float(x, default=0.0):
    if x is None:
        return default
    if isinstance(x, bool):
        return 1.0 if x else 0.0
    if isinstance(x, (int, float)):
        return float(x)
    s = str(x).strip()
    if s == "":
        return default
    try:
        return float(s)
    except Exception:
        return default


def to_int(x, default=0):
    return int(to_float(x, default) + 0.0000001)


def str_to_arr(s):
    if s is None:
        return []
    if isinstance(s, (int, float)):
        if abs(float(s)) < EPS:
            return []
        return [float(s)]
    text = str(s).strip()
    if text == "" or text == "0":
        return []
    out = []
    parts = text.replace(";", ",").replace("|", ",").split(",")
    i = 0
    while i < len(parts):
        p = parts[i].strip()
        i = i + 1
        if p == "":
            continue
        try:
            out.append(float(p))
        except Exception:
            continue
    return out


def arr_to_str(arr):
    if arr is None or len(arr) == 0:
        return ""
    parts = []
    i = 0
    while i < len(arr):
        parts.append("%.6g" % float(arr[i]))
        i = i + 1
    return ",".join(parts)


def ring_push(s, x, cap):
    arr = str_to_arr(s)
    arr.append(float(x))
    cap_i = to_int(cap, 288)
    if cap_i < 16:
        cap_i = 16
    if cap_i > 2000:
        cap_i = 2000
    if len(arr) > cap_i:
        arr = arr[len(arr) - cap_i :]
    return arr_to_str(arr), len(arr)


def median(xs):
    if xs is None or len(xs) == 0:
        return 0.0
    ys = sorted(xs)
    n = len(ys)
    mid = n // 2
    if n % 2 == 1:
        return float(ys[mid])
    return 0.5 * (float(ys[mid - 1]) + float(ys[mid]))


def quantile(xs, q):
    if xs is None or len(xs) == 0:
        return 0.0
    ys = sorted(xs)
    n = len(ys)
    if n == 1:
        return float(ys[0])
    pos = q * (n - 1)
    lo = int(pos)
    hi = lo + 1
    if hi >= n:
        return float(ys[n - 1])
    w = pos - lo
    return float(ys[lo]) * (1.0 - w) + float(ys[hi]) * w


def mat_copy(A):
    out = []
    i = 0
    while i < len(A):
        row = []
        j = 0
        while j < len(A[i]):
            row.append(float(A[i][j]))
            j = j + 1
        out.append(row)
        i = i + 1
    return out


def solve_nxn(A_in, b_in):
    n = len(b_in)
    A = mat_copy(A_in)
    b = []
    i = 0
    while i < n:
        b.append(float(b_in[i]))
        i = i + 1
    i = 0
    while i < n:
        piv = i
        r = i + 1
        best = abs(A[i][i])
        while r < n:
            v = abs(A[r][i])
            if v > best:
                best = v
                piv = r
            r = r + 1
        if best < 1e-12:
            return None
        if piv != i:
            tmp = A[i]
            A[i] = A[piv]
            A[piv] = tmp
            tb = b[i]
            b[i] = b[piv]
            b[piv] = tb
        diag = A[i][i]
        r = i + 1
        while r < n:
            f = A[r][i] / diag
            c = i
            while c < n:
                A[r][c] = A[r][c] - f * A[i][c]
                c = c + 1
            b[r] = b[r] - f * b[i]
            r = r + 1
        i = i + 1
    x = [0.0] * n
    i = n - 1
    while i >= 0:
        s = b[i]
        c = i + 1
        while c < n:
            s = s - A[i][c] * x[c]
            c = c + 1
        if abs(A[i][i]) < 1e-12:
            return None
        x[i] = s / A[i][i]
        i = i - 1
    return x


def col_mean_std(X, j):
    n = len(X)
    if n <= 1:
        return 0.0, 0.0
    s = 0.0
    i = 0
    while i < n:
        s = s + X[i][j]
        i = i + 1
    mu = s / float(n)
    v = 0.0
    i = 0
    while i < n:
        d = X[i][j] - mu
        v = v + d * d
        i = i + 1
    sig = (v / float(n - 1)) ** 0.5
    return mu, sig


def col_corr(X, j, k):
    n = len(X)
    if n <= 2:
        return 0.0
    mj, sj = col_mean_std(X, j)
    mk, sk = col_mean_std(X, k)
    if sj < 1e-8 or sk < 1e-8:
        return 1.0
    s = 0.0
    i = 0
    while i < n:
        s = s + (X[i][j] - mj) * (X[i][k] - mk)
        i = i + 1
    return s / (float(n - 1) * sj * sk)


def ridge_ols(X, y):
    n = len(y)
    if n == 0 or len(X) == 0:
        return None
    p = len(X[0])
    AtA = []
    r = 0
    while r < p:
        row = [0.0] * p
        AtA.append(row)
        r = r + 1
    Aty = [0.0] * p
    i = 0
    while i < n:
        xi = X[i]
        yi = float(y[i])
        a = 0
        while a < p:
            Aty[a] = Aty[a] + xi[a] * yi
            b = a
            while b < p:
                AtA[a][b] = AtA[a][b] + xi[a] * xi[b]
                b = b + 1
            a = a + 1
        i = i + 1
    a = 0
    while a < p:
        b = 0
        while b < a:
            AtA[a][b] = AtA[b][a]
            b = b + 1
        a = a + 1
    a = 1
    while a < p:
        AtA[a][a] = AtA[a][a] + RIDGE
        a = a + 1
    return solve_nxn(AtA, Aty)


def predict_row(beta, row):
    s = 0.0
    i = 0
    while i < len(beta):
        s = s + beta[i] * row[i]
        i = i + 1
    return s


def r2_score(y, yhat):
    n = len(y)
    if n < 2:
        return 0.0
    ym = 0.0
    i = 0
    while i < n:
        ym = ym + y[i]
        i = i + 1
    ym = ym / float(n)
    ss_tot = 0.0
    ss_res = 0.0
    i = 0
    while i < n:
        dy = y[i] - ym
        ss_tot = ss_tot + dy * dy
        er = y[i] - yhat[i]
        ss_res = ss_res + er * er
        i = i + 1
    if ss_tot < EPS:
        return 0.0
    v = 1.0 - ss_res / ss_tot
    if v < -2.0:
        return -2.0
    if v > 1.0:
        return 1.0
    return v


def fit_physical(X, y, prefer_col):
    n = len(y)
    if n < 8:
        return None
    p = len(X[0])
    active = [0]
    j = 1
    while j < p:
        mu, sig = col_mean_std(X, j)
        if sig >= 1e-6:
            active.append(j)
        j = j + 1
    if 1 not in active:
        return None
    if (2 in active) and (3 in active):
        if abs(col_corr(X, 2, 3)) > 0.97:
            keep_p = prefer_col if prefer_col in active else 2
            nxt = [0, 1]
            if keep_p in active:
                nxt.append(keep_p)
            active = nxt
    Z = []
    mu = [0.0] * p
    sig = [1.0] * p
    j = 0
    while j < p:
        if (j in active) and (j != 0):
            mu[j], sig[j] = col_mean_std(X, j)
            if sig[j] < 1e-8:
                sig[j] = 1.0
        j = j + 1
    i = 0
    while i < n:
        row = []
        k = 0
        while k < len(active):
            j = active[k]
            if j == 0:
                row.append(1.0)
            else:
                row.append((X[i][j] - mu[j]) / sig[j])
            k = k + 1
        Z.append(row)
        i = i + 1
    coef_z = ridge_ols(Z, y)
    if coef_z is None:
        return None
    beta = [0.0] * p
    beta[0] = coef_z[0]
    k = 1
    while k < len(active):
        j = active[k]
        beta[j] = coef_z[k] / sig[j]
        beta[0] = beta[0] - beta[j] * mu[j]
        k = k + 1
    return beta


def robust_fit(X, y, prefer_col):
    beta = fit_physical(X, y, prefer_col)
    if beta is None:
        return None
    resid = []
    i = 0
    while i < len(y):
        resid.append(y[i] - predict_row(beta, X[i]))
        i = i + 1
    med = median(resid)
    absd = []
    i = 0
    while i < len(resid):
        absd.append(abs(resid[i] - med))
        i = i + 1
    mad = median(absd)
    scale = 1.4826 * mad
    if scale < 0.05:
        scale = 0.05
    X2 = []
    y2 = []
    i = 0
    while i < len(y):
        if abs(resid[i] - med) <= MAD_K * scale:
            X2.append(X[i])
            y2.append(y[i])
        i = i + 1
    if len(y2) < 12:
        return beta
    beta2 = fit_physical(X2, y2, prefer_col)
    if beta2 is None:
        return beta
    return beta2


def finite_ok(x, lo, hi):
    v = to_float(x, 1e30)
    if v != v:
        return 0
    if v < lo or v > hi:
        return 0
    return 1


cap = to_float(cap, 288.0)
ma_n = to_float(ma_n, 10.0)
min_n = to_float(min_n, 50.0)
if ma_n < 1.0:
    ma_n = 1.0
if min_n < 16.0:
    min_n = 16.0

fit_trig = to_int(fit_trig, 0)
init_trig = to_int(init_trig, 0)
fit_code = 0
r2_2 = to_float(r2_2, 0.0)
r2_3 = to_float(r2_3, 0.0)
n_buf = to_int(n_buf, 0)

if init_trig != 0:
    s_c1 = ""
    s_c3 = ""
    s_p2 = ""
    s_p3 = ""
    s_s1 = ""
    s_s3 = ""
    a_c1 = 0.0
    a_c3 = 0.0
    a_p2 = 0.0
    a_p3 = 0.0
    a_s1 = 0.0
    a_s3 = 0.0
    a_n = 0.0
    n_buf = 0
    init_trig = 0
    fit_trig = 0
    fit_code = 5
else:
    c1 = to_float(coal1, 0.0)
    c3 = to_float(coal3, 0.0)
    pv2 = to_float(p2, 0.0)
    pv3 = to_float(p3, 0.0)
    st1 = to_float(steam1, 0.0)
    st3 = to_float(steam3, 0.0)
    ok = 1
    if finite_ok(c1, 0.0, 80.0) == 0:
        ok = 0
    if finite_ok(c3, 0.0, 80.0) == 0:
        ok = 0
    if finite_ok(pv2, 4.0, 16.0) == 0:
        ok = 0
    if finite_ok(pv3, 4.0, 16.0) == 0:
        ok = 0
    if finite_ok(st1, 0.0, 400.0) == 0:
        ok = 0
    if finite_ok(st3, 0.0, 400.0) == 0:
        ok = 0
    if ok == 1:
        a_c1 = to_float(a_c1, 0.0) + c1
        a_c3 = to_float(a_c3, 0.0) + c3
        a_p2 = to_float(a_p2, 0.0) + pv2
        a_p3 = to_float(a_p3, 0.0) + pv3
        a_s1 = to_float(a_s1, 0.0) + st1
        a_s3 = to_float(a_s3, 0.0) + st3
        a_n = to_float(a_n, 0.0) + 1.0
        if a_n + EPS >= ma_n:
            den = a_n if a_n > EPS else 1.0
            s_c1, n_buf = ring_push(s_c1, a_c1 / den, cap)
            s_c3, n_buf = ring_push(s_c3, a_c3 / den, cap)
            s_p2, n_buf = ring_push(s_p2, a_p2 / den, cap)
            s_p3, n_buf = ring_push(s_p3, a_p3 / den, cap)
            s_s1, n_buf = ring_push(s_s1, a_s1 / den, cap)
            s_s3, n_buf = ring_push(s_s3, a_s3 / den, cap)
            a_c1 = 0.0
            a_c3 = 0.0
            a_p2 = 0.0
            a_p3 = 0.0
            a_s1 = 0.0
            a_s3 = 0.0
            a_n = 0.0

    arr_c1 = str_to_arr(s_c1)
    arr_c3 = str_to_arr(s_c3)
    arr_p2 = str_to_arr(s_p2)
    arr_p3 = str_to_arr(s_p3)
    arr_s1 = str_to_arr(s_s1)
    arr_s3 = str_to_arr(s_s3)
    n_buf = len(arr_c1)
    nmin = n_buf
    if len(arr_c3) < nmin:
        nmin = len(arr_c3)
    if len(arr_p2) < nmin:
        nmin = len(arr_p2)
    if len(arr_p3) < nmin:
        nmin = len(arr_p3)
    if len(arr_s1) < nmin:
        nmin = len(arr_s1)
    if len(arr_s3) < nmin:
        nmin = len(arr_s3)
    n_buf = nmin

    if fit_trig != 0:
        fit_trig = 0
        if nmin < to_int(min_n, 50):
            fit_code = 2
        else:
            X2 = []
            y2 = []
            X3 = []
            y3 = []
            i = 0
            while i < nmin:
                row2 = [1.0, arr_c1[i], arr_p2[i], arr_p3[i]]
                row3 = [1.0, arr_c3[i], arr_p2[i], arr_p3[i]]
                X2.append(row2)
                y2.append(arr_s1[i])
                X3.append(row3)
                y3.append(arr_s3[i])
                i = i + 1
            beta_b02 = robust_fit(X2, y2, 2)
            beta_b03 = robust_fit(X3, y3, 3)
            if beta_b02 is None or beta_b03 is None:
                fit_code = 3
            elif beta_b02[1] < MIN_COAL_GAIN or beta_b03[1] < MIN_COAL_GAIN:
                fit_code = 4
            else:
                yh2 = []
                yh3 = []
                i = 0
                while i < nmin:
                    yh2.append(predict_row(beta_b02, X2[i]))
                    yh3.append(predict_row(beta_b03, X3[i]))
                    i = i + 1
                a0 = beta_b02[0]
                a1 = beta_b02[1]
                a2 = beta_b02[2]
                a3 = beta_b02[3]
                b0 = beta_b03[0]
                b1 = beta_b03[1]
                b2 = beta_b03[2]
                b3 = beta_b03[3]
                k2 = quantile(arr_c1, 0.05)
                k3 = quantile(arr_c3, 0.05)
                r2_2 = r2_score(y2, yh2)
                r2_3 = r2_score(y3, yh3)
                fit_code = 1

s_c1 = arr_to_str(str_to_arr(s_c1))
s_c3 = arr_to_str(str_to_arr(s_c3))
s_p2 = arr_to_str(str_to_arr(s_p2))
s_p3 = arr_to_str(str_to_arr(s_p3))
s_s1 = arr_to_str(str_to_arr(s_s1))
s_s3 = arr_to_str(str_to_arr(s_s3))
n_buf = to_float(n_buf, 0.0)
fit_trig = to_float(fit_trig, 0.0)
init_trig = to_float(init_trig, 0.0)
fit_code = to_float(fit_code, 0.0)
