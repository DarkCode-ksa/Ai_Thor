def central_logic(domain_output):
    file = domain_output.get('file')
    domain = domain_output.get('domain')
    decision = 'validated' if file and domain else 'skip'
    return {'file': file, 'domain': domain, 'decision': decision, 'params': {}}
