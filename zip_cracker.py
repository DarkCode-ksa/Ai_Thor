import zipfile
import itertools
import os
from logger import log_event

def generate_charset(use_upper, use_lower, use_digits, use_symbols):
    charset = ''
    if use_upper:
        charset += 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    if use_lower:
        charset += 'abcdefghijklmnopqrstuvwxyz'
    if use_digits:
        charset += '0123456789'
    if use_symbols:
        charset += '!@#$%^&*()-=+[]{};:,.<>?'
    return charset

def crack_zip(zippath, minlen=4, maxlen=6, use_upper=True, use_lower=True, use_digits=True, use_symbols=False):
    if not zippath:
        log_event("ℹ️ No ZIP path provided; skipping cracking.")
        return None

    if not os.path.exists(zippath):
        log_event(f"❌ File not found: {zippath}")
        return None

    charset = generate_charset(use_upper, use_lower, use_digits, use_symbols)
    if not charset:
        log_event("❌ Charset empty — enable at least one character set.")
        return None

    log_event(f"🔐 Starting brute-force on {zippath} (min={minlen}, max={maxlen})")

    try:
        with zipfile.ZipFile(zippath) as zf:
            namelist = zf.namelist()
            if not namelist:
                log_event("❌ ZIP archive is empty.")
                return None
            target = namelist[0]

            for length in range(minlen, maxlen + 1):
                log_event(f"🔁 Trying length {length}...")
                for attempt in itertools.product(charset, repeat=length):
                    password = ''.join(attempt)
                    try:
                        zf.read(target, pwd=password.encode('utf-8'))
                        log_event(f"✅ Password found: {password}")
                        return password
                    except RuntimeError:
                        continue
                    except zipfile.BadZipFile:
                        log_event("❌ Bad ZIP file.")
                        return None
                    except Exception:
                        continue
    except zipfile.BadZipFile:
        log_event("❌ Not a valid ZIP file.")
        return None
    except Exception as e:
        log_event(f"❌ Unexpected error during cracking: {e}")
        return None

    log_event("❌ Password not found in given range/charset.")
    return None
