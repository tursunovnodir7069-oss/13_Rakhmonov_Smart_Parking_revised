"""Paper 13: analytical checks of Sects. 3.4-3.5 that do not need the DES.
(1) Upper bound of the effect of the guided driving speed v_g (Eq. 4): the aisle term is U_g*L/v_g with
    E[U_g] = 1/(N_fg + 1) <= 1/2 and circulation length L = 210 m; all DES runs used v_g = 3.0 m/s.
(2) Share of the combined time saving that does not depend on ANPR (search savings only)."""
L, vg0 = 210.0, 3.0
conv, guided = 5.46, 0.76          # weekend means of the re-implemented DES, min (Table 5)
for vg in (2.0, 1.35):
    inc = L*0.5*(1/vg - 1/vg0)/60
    print(f"v_g = {vg:4.2f} m/s: guided mean rises by at most {inc:.2f} min to <= {guided+inc:.2f} min; "
          f"reduction >= {100*(1-(guided+inc)/conv):.0f}%")
inc = L*0.5*(1/vg0 - 1/4.0)/60; print(f"v_g = 4.00 m/s: guided mean falls by at most {inc:.2f} min")
# (2) day-type weights: 5 weekdays, 2 weekend days; vehicles per day from 40 simulated days (Table 3)
veh = {"weekday": 64823/40, "weekend": 100676/40}
comb = {"weekday": 2.94, "weekend": 5.09}; search = {"weekday": 2.43, "weekend": 4.13}
w = {"weekday": 5/7, "weekend": 2/7}
f = sum(w[d]*veh[d]*search[d] for d in w)/sum(w[d]*veh[d]*comb[d] for d in w)
print(f"search savings = {100*f:.0f}% of the combined saving; fuel {5004*f:,.0f} L/month, CO2 {11.6*f:.1f} t/month; "
      f"payback scales from 7.1 to about {7.1/f:.1f} months if O&M is small (recompute with the appraisal script)")
