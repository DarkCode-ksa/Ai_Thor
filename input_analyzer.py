import os

def analyze_inputs(search_path="."):
    file_types = {
        '.txt': 'text', '.md': 'text', '.json': 'text',
        '.jpg': 'image', '.jpeg': 'image', '.png': 'image',
        '.mp4': 'video', '.avi': 'video', '.wav': 'audio', '.flac': 'audio', '.zip': 'archive'
    }
    inputs = []
    try:
        for file in sorted(os.listdir(search_path)):
            ext = os.path.splitext(file)[1].lower()
            if ext in file_types:
                inputs.append({'file': file, 'type': file_types[ext]})
    except Exception:
        pass
    return inputs
