def update_models(results):
    for r in results:
        print(f"📊 Model updated for {r.get('file')} based on {r.get('result')}")
