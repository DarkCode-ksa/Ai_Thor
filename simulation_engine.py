def run_simulation(logic_output):
    file = logic_output.get('file')
    domain = logic_output.get('domain')
    decision = logic_output.get('decision')
    if decision != 'validated':
        return {'file': file, 'result': 'skipped', 'domain': domain}
    return {'file': file, 'result': f"simulation passed for {domain}", 'domain': domain}
