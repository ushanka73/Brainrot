import json
import os
import config

def muat_rekor():
    if not os.path.exists(config.FILE_REKOR):
        return None
    try:
        with open(config.FILE_REKOR, "r", encoding="utf-8") as f:
            data = json.load(f)
        lantai = data.get("top_floor")
        if isinstance(lantai, int) and lantai >= 1:
            return lantai
    except (OSError, ValueError, TypeError):
        pass
    return None


def simpan_rekor(lantai):
    if not isinstance(lantai, int) or lantai < 1:
        return muat_rekor()

    rekor_lama = muat_rekor()
    rekor_baru = lantai if rekor_lama is None else max(rekor_lama, lantai)
    with open(config.FILE_REKOR, "w", encoding="utf-8") as f:
        json.dump({"top_floor": rekor_baru}, f, indent=2)
    return rekor_baru