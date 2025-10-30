from aiinputagent import AIInputAgent
from zip_cracker import crack_zip
from input_analyzer import analyze_inputs
from domain_mapper import map_domain
from central_logic import central_logic
from simulation_engine import run_simulation
from feedback_learner import update_models
from result_saver import save_results
from logger import log_event
import json
import os

AIS_LOG = "aisessionlog.json"
SIM_RESULTS = "simulation_results.json"
CRACKED = "cracked_passwords.json"

def main():
    log_event("🔹 Starting AdaptiveSimCore session")
    agent = AIInputAgent()
    settings = agent.collect_settings()

    zippath = settings.get('zippath')
    if zippath and os.path.exists(zippath):
        pwd = crack_zip(
            zippath=zippath,
            minlen=settings.get('minlen', 4),
            maxlen=settings.get('maxlen', 6),
            use_upper=settings.get('useupper', True),
            use_lower=settings.get('uselower', True),
            use_digits=settings.get('usedigits', True),
            use_symbols=settings.get('usesymbols', False)
        )
        if pwd:
            try:
                with open(CRACKED, "w", encoding="utf-8") as f:
                    json.dump({"zip": zippath, "password": pwd}, f, indent=2)
            except Exception:
                pass

    inputs = analyze_inputs()
    log_event(f"🔍 Found inputs: {inputs}")

    domain_items = [map_domain(i['file'], i['type']) for i in inputs]
    log_event(f"🧭 Domain mapped items: {domain_items}")

    logic_outputs = [central_logic(di) for di in domain_items]
    sim_results = [run_simulation(lo) for lo in logic_outputs]
    log_event(f"⚙️ Simulation results: {sim_results}")

    update_models(sim_results)
    save_results(sim_results, filename=SIM_RESULTS)

    try:
        with open(AIS_LOG, "w", encoding="utf-8") as f:
            json.dump({"settings": settings, "inputs": inputs}, f, indent=2, ensure_ascii=False)
    except Exception:
        pass

    log_event("✅ AdaptiveSimCore session completed")

if __name__ == "__main__":
    main()
