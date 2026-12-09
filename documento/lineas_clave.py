# --- Limpieza (src/limpieza.py, src/pipeline.py) ---
b = invalidos_a_nan(big5, ITEMS_BIG5, maximo=5).dropna(subset=ITEMS_BIG5)   # 0 = sin respuesta
b = b[b[ITEMS_BIG5].std(axis=1) > 0]                                        # quita a quien contestó todo igual
b = recodificar_inversos(b, INVERSOS_BIG5, maximo=5)                        # x -> 6 - x  (SAPA: 7 - x)
R = b[ITEMS_BIG5].corr()                                                     # SAPA: por pares, min_periods=30

# --- Supuestos (src/supuestos.py) ---
inv = np.linalg.inv(R); d = np.sqrt(np.diag(inv)); Q = -inv / np.outer(d, d)  # correlaciones parciales
kmo = (R_fuera**2).sum() / ((R_fuera**2).sum() + (Q_fuera**2).sum())
chi2 = -(n - 1 - (2*p + 5) / 6) * np.linalg.slogdet(R)[1]                     # Bartlett, gl = p(p-1)/2

# --- Número de factores (src/n_factores.py) ---
vp = np.sort(np.linalg.eigvalsh(R))[::-1]                                     # Kaiser: (vp > 1).sum()
azar = np.percentile([vp_de(np.corrcoef(normal(n, p), rowvar=False)) for _ in range(100)], 95, axis=0)
for m in range(1, 21):                                                        # MAP de Velicer
    parcial = R - A_pc[:, :m] @ A_pc[:, :m].T; parcial /= np.outer(sd, sd); map_[m] = (parcial_fuera**2).mean()

# --- Ejes principales iterados + promax (src/extraccion.py) ---
h2 = 1 - 1 / np.diag(np.linalg.inv(R))                                        # comunalidad inicial (SMC)
while cambio > 1e-6:
    Rr = R.copy(); np.fill_diagonal(Rr, h2)                                   # matriz reducida
    val, vec = np.linalg.eigh(Rr)
    A = vec[:, mayores_k] * np.sqrt(val[mayores_k])
    h2_nueva = (A**2).sum(axis=1); cambio = abs(h2_nueva - h2).max(); h2 = h2_nueva
rot = Rotator(method="promax"); patron = rot.fit_transform(A); Phi = rot.phi_

# --- SAPA: suavizado y congruencia de Tucker (src/replicacion.py, src/extraccion.py) ---
val, vec = np.linalg.eigh(R_pares); val[val < 1e-12] = 1e-10                  # matriz no definida positiva
R_suave = cov2cor(vec @ np.diag(val * p / val.sum()) @ vec.T)
tucker = (A_big5 * A_sapa).sum(0) / np.sqrt((A_big5**2).sum(0) * (A_sapa**2).sum(0))
