"""Hranice konce S14f nanečisto při velikosti „Střed“. Vstup: výstup bez cíle ze scripts/test_s14x.py (/tmp/s14x.pkl).
Bloky 10 dnů, 20 000 cest. Není to test strategie, jen rozdělení výsledků známého modelu."""
import pickle
import numpy as np
d = pickle.load(open('/tmp/s14x.pkl', 'rb'))['bez'][0]
d = d[d.index >= '2019-01-01']
r, n = d.r.to_numpy(), d.n.to_numpy()
print('dnů', len(r), 'ročně %', r.mean()*25200, 'Sharpe', r.mean()/r.std()*252**.5, 'obchodů za den', n.mean())
rng = np.random.default_rng(1); B, N, K = 20000, 250, 10
ix = ((rng.integers(0, len(r), (B, N//K))[:, :, None] + np.arange(K)) % len(r)).reshape(B, N)
for jm, x in (('výhoda jako 2019+', r), ('poloviční výhoda', r - r.mean()/2), ('žádná výhoda', r - r.mean()), ('prodělává stejně', r - 2*r.mean())):
    p = x[ix].cumsum(1); dd = (np.maximum.accumulate(np.maximum(p, 0), 1) - p); m = dd.max(1)
    t = n[ix].cumsum(1); print(f'\n{jm}')
    print('  propad od vrcholu do 250 dnů, 50/90/95/99 %:', np.round(np.percentile(m, [50, 90, 95, 99])*100, 1))
    for h in (8, 10, 12, 13, 14, 15): print(f'  konec při {h} %: {100*(m >= h/100).mean():.1f} %', end='')
    print(f'\n  −6 % od startu do 250 dnů: {100*(p.min(1) <= -.06).mean():.0f} %, −10 %: {100*(p.min(1) <= -.10).mean():.1f} %')
    for c in (50, 100, 250):
        j = (t >= c).argmax(1); ok = t[:, -1] >= c
        if ok.mean() > .5: v = p[np.arange(B), j][ok]; print(f'  po {c} obch. (~{np.median(j[ok])+1:.0f} dnů): v mínusu {100*(v < 0).mean():.0f} %, 5/50/95 %: {np.round(np.percentile(v, [5, 50, 95])*100, 1)}')
    v = p[:, -1]; print(f'  po 250 dnech v mínusu {100*(v < 0).mean():.0f} %')
print('\nSpojené pravidlo: konec při −10 % od startu, nebo −15 % od vrcholu, nebo mínus po 250 dnech')
for jm, x in (('výhoda jako 2019+', r), ('poloviční', r - r.mean()/2), ('žádná', r - r.mean()), ('opačná', r - 2*r.mean())):
    p = x[ix].cumsum(1); dd = np.maximum.accumulate(np.maximum(p, 0), 1) - p
    h = (p.min(1) <= -.10) | (dd.max(1) >= .15); print(f'  {jm}: hned {100*h.mean():.0f} %, celkem {100*(h | (p[:, -1] < 0)).mean():.0f} %')
