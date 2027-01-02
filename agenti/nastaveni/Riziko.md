---
tags: [nastaveni-agent]
stop: false
---
# Riziko

Limity pro agenta 3. Platí pro účet nanečisto i pro MT5. Čísla jsou z plánu „Střed“ ([[docs/risk-plan-challenge|plán rizika]]), časy výpadku jsou ODHAD.

**Nouzové vypnutí:** zaškrtni nahoře `stop`. Do minuty se na MT5 zavřou obchody agentů a nic nového se neotevře. Měření nanečisto běží dál.

| Položka | Co se stane |
|---|---|
| `denni_stop_pct` | při téhle denní ztrátě se vše zavře a do konce dne je klid |
| `tydenni_stop_pct` | totéž do pondělí |
| `celkovy_stop_pct` | totéž natrvalo. Na MT5 pokračuje, až tady limit změníš. |
| `max_paka` | větší pozici agent zmenší |
| `vypadek_min` | když ceny nechodí tolik minut, neotvírá se |
| `vypadek_zavri_min` | když nechodí tolik minut, zavře se i otevřená pozice |

```json
{
  "denni_stop_pct": 1.5,
  "tydenni_stop_pct": 4,
  "celkovy_stop_pct": 6,
  "max_paka": 4,
  "vypadek_min": 3,
  "vypadek_zavri_min": 15
}
```
