"""World Forge balance model: Flux budget of every Forge stage.

Each recipe: outputs, inputs, seconds, machine. Costs are resolved to raw Void Flux (mB) plus
machine-seconds, using one chosen route per product (the main route). Byproducts are credited
at zero (they are consumed elsewhere; see docs/stages-2-5.md s6). Run: python3 tools/balance.py
Numbers here must match the scripts (pack/kubejs/server_scripts/*). This is arithmetic, not a playtest.
"""
# product -> (amount made, {input: amount}, seconds, machine)
R = {
  'mote':        (1, {'flux': 100}, 2, 'Flux Condenser'),
  'inert':       (1, {'mote': 2}, 1, 'Press (compacting)'),
  'forged':      (3, {'inert': 4}, 5, 'Strata Press'),
  'ferrous':     (1, {'forged': 2, 'inert': 2, 'flux': 100}, 10, 'Strata Press'),
  'cupric':      (1, {'forged': 2, 'inert': 1, 'water': 250}, 10, 'Strata Press'),
  'pale':        (1, {'forged': 2, 'inert': 1, 'brine': 100}, 10, 'Strata Press'),
  'crust_charge':(1, {'forged': 2, 'flux': 100}, 5, 'Strata Press'),
  'dross':       (1, {}, 0, '-'),            # byproduct: 1 per 3 Forged Stone (+ crushing)
  'biomass':     (2, {'dross': 1, 'water': 250}, 10, 'Cultivation Planter'),
  'biofuel':     (1, {'biomass': 4}, 1, 'Press (compacting)'),
  'heat':        (400, {'dross': 1, 'biofuel': 1}, 6, 'Lode Smelter'),
  # Tower, per section-cycle averaged over a 4-section tower (5 s): 400 flux + 100 heat -> 250 W, 100 brine, 100 vapor, 100 magma
  'tower4':      (1, {'flux': 400, 'heat': 100}, 5, 'Fractional Tower'),
  'water':       (250, {'tower4': 1}, 0, '-'),   # tower water share (tap adds 10 mB/s free)
  'brine':       (100, {'tower4': 1}, 0, '-'),
  'vapor':       (100, {'tower4': 1}, 0, '-'),
  'magma':       (100, {'tower4': 1}, 0, '-'),
  'flow_charge': (1, {'forged': 1, 'water': 250, 'magma': 100}, 5, 'Charge Former'),
  'breath':      (150, {'vapor': 200, 'flux': 100}, 5, 'Atmospheric Condenser'),
  'cold_vapor':  (50, {}, 0, '-'),              # byproduct of breath
  'storm':       (1, {}, 6, 'Charge Collector (Ashen Field)'),   # 90 s at the station; the Field outpost is the real source
  'glass':       (1, {'forged': 1, 'brine': 50}, 2.5, 'Leaching Vat'),
  'air_charge':  (1, {'glass': 1, 'breath': 200, 'storm': 1}, 5, 'Charge Former'),
  'spore_acid':  (100, {'biomass': 2, 'water': 250}, 10, 'Spore Culturer'),
  'dirt':        (1, {'dross': 1, 'water': 250, 'breath': 100}, 1, 'Mixer'),
  'grove_spore': (1, {}, 15, 'Spore Harvester (Grove)'),
  'living_soil': (2, {'dirt': 1, 'biomass': 2, 'breath': 100, 'spore_acid': 100, 'grove_spore': 1}, 10, 'Cultivation Vat'),
  'life_charge': (1, {'living_soil': 1, 'spore_acid': 200, 'biomass': 2}, 5, 'Charge Former'),
  'quartz':      (1, {'cupric': 1, 'brine': 250}, 10, 'Leaching Vat'),
  'redstone':    (2, {'ferrous': 1, 'brine': 250}, 10, 'Leaching Vat'),
  'resonant':    (1, {'quartz': 1, 'redstone': 2, 'storm': 1, 'cold_vapor': 100}, 10, 'Resonance Chamber'),
  'genesis_charge': (1, {'resonant': 1, 'living_soil': 1, 'magma': 100, 'breath': 100}, 5, 'Charge Former'),
}
# Tower water/brine/vapor/magma all come from the same tower cycle: split its cost 4 ways by mB share.
SPLIT = {'water': 0.25, 'brine': 0.25, 'vapor': 0.25, 'magma': 0.25}

def unit_costs(cooled=False):
    """Fixed-point solve of Flux and machine-seconds per unit (the web has loops: water -> heat -> biofuel -> water)."""
    items = list(R)
    c = {k: 0.0 for k in items}; c['flux'] = 1.0
    m = {k: {} for k in items}; m['flux'] = {}
    for _ in range(300):
        for it in items:
            made, ins, secs, machine = R[it]
            share = SPLIT.get(it, 1.0)
            ins = dict(ins)
            if it == 'tower4' and cooled:   # cooled tower: same inputs make 1.5x the fractions
                made = 1.5
            f = sum(c[k] * v for k, v in ins.items()) * share / made
            mm = {}
            if secs: mm[machine] = secs * share / made
            for k, v in ins.items():
                for mk, mv in m[k].items(): mm[mk] = mm.get(mk, 0) + mv * v * share / made
            c[it], m[it] = f, mm
    return c, m

SUPPLY = {1: 2 * (50 + 3 * 10), 2: 4 * (50 + 6 * 10), 3: 6 * (50 + 10 * 10), 4: 6 * (50 + 14 * 10), 5: 8 * (50 + 14 * 10)}
# Forge cycle length (s) per stage. Stage I is 40 s x 15 cycles = 10 min (Marco: 10 min Stage I run).
CYCLE = {1: 40, 2: 30, 3: 30, 4: 30, 5: 30}
# Forge cycle (per 30 s) per stage; must match pack/kubejs/server_scripts/worldforge_stages.js
FORGE = {
  1: {'forged': 6, 'ferrous': 1, 'cupric': 1, 'crust_charge': 1},
  2: {'forged': 10, 'ferrous': 2, 'cupric': 1, 'pale': 1, 'water': 1000, 'magma': 200, 'flow_charge': 1},
  3: {'forged': 20, 'ferrous': 4, 'cupric': 3, 'pale': 2, 'water': 2000, 'magma': 400, 'breath': 600, 'storm': 1, 'air_charge': 1},
  4: {'forged': 22, 'ferrous': 4, 'cupric': 3, 'pale': 2, 'water': 2000, 'magma': 400, 'breath': 600, 'storm': 1,
      'living_soil': 4, 'biomass': 8, 'resonant': 1, 'life_charge': 1},
  5: {'forged': 24, 'ferrous': 5, 'cupric': 4, 'pale': 3, 'water': 3000, 'magma': 600, 'breath': 1000, 'storm': 2,
      'living_soil': 4, 'biomass': 12, 'resonant': 2, 'genesis_charge': 1},
}
# Kinetic upkeep guess: SU the stage's machines draw, paid by Turbines at 25 mB/s per 2048 SU (scaled down by stators).
# 2026-12-10 (Marco: Create stronger): Turbine SU doubled and Create machine stress halved, so upkeep is about half
# the old 25/75/125/150/200; Stage I still runs one Turbine full time.
TURBINE_MB = {1: 25, 2: 40, 3: 65, 4: 75, 5: 100}
# Fractional Tower cooled by Cold Vapor from Stage III: x1.5 output for the same Flux -> fluid costs / 1.5
COOLED_FROM = 3

# Custom Machinery Create 'scaling' (checked in CM Create 1.2.7 bytecode, 2026-12-10): recipe speed = network RPM /
# the recipe's RPM, every tick, uncapped. So machines grow in place by spinning faster (Stators, speed controllers),
# and the stress they draw grows with RPM, so the Turbines (= Flux) pay for it. Base RPM per machine and the network
# RPM a player has at each stage (Turbine Stators: 64 -> 128 at Stage I-II, 256 with 3 Stators from Stage III).
BASE_RPM = {'Flux Condenser': 32, 'Strata Press': 64, 'Cultivation Planter': 32, 'Lode Smelter': 64, 'Leaching Vat': 32,
            'Spore Culturer': 32, 'Atmospheric Condenser': 64, 'Charge Former': 64, 'Resonance Chamber': 128,
            'Cultivation Vat': 64, 'Fractional Tower': 64}
NET_RPM = {1: 128, 2: 128, 3: 256, 4: 256, 5: 256}
MAX_COPIES = 4   # anti-spam target: at the stage's network RPM no machine type needs more than this many running

def report():
    ok = True
    for st, need in FORGE.items():
        c, m = unit_costs(cooled=st >= COOLED_FROM)
        flux = sum(c[k] * v for k, v in need.items())
        machines = {}
        for k, v in need.items():
            for mk, mv in m[k].items(): machines[mk] = machines.get(mk, 0) + mv * v
        per_s = flux / CYCLE[st] + TURBINE_MB[st]
        share = per_s / SUPPLY[st]
        flag = 'OK' if 0.65 <= share <= 0.85 else 'CHECK'
        if flag != 'OK': ok = False
        print('Stage %d: %5.0f mB Flux per cycle -> %4.0f mB/s with turbines; supply %4d mB/s; %3.0f%% [%s]'
              % (st, flux, per_s, SUPPLY[st], share * 100, flag))
        print('   machines busy at base RPM: ' + ', '.join('%s %.1f' % (k, v / CYCLE[st]) for k, v in sorted(machines.items()) if v / CYCLE[st] >= 0.05))
        geared = {k: v / CYCLE[st] / max(1.0, NET_RPM[st] / BASE_RPM.get(k, NET_RPM[st])) for k, v in machines.items()}
        print('   at %d RPM: ' % NET_RPM[st] + ', '.join('%s %.1f' % (k, v) for k, v in sorted(geared.items()) if v >= 0.05))
        spam = [k for k, v in geared.items() if v > MAX_COPIES]
        if spam: ok = False; print('   SPAM: more than %d copies of %s' % (MAX_COPIES, ', '.join(spam)))
    c, m = unit_costs()
    print('Unit Flux cost (mB): ' + ', '.join('%s %.0f' % (k, c[k]) for k in ['inert','forged','ferrous','cupric','pale','water','magma','breath','living_soil','resonant']))
    return ok

if __name__ == '__main__':
    import sys
    sys.exit(0 if report() else 1)
