#!/usr/bin/env python3
"""Vẽ các cảnh trong scenes/ (mỗi cảnh gắn với đường dẫn một ảnh trong TOEIC/).

  render_scenes.py --list [chữ lọc]            liệt kê cảnh (đường dẫn ảnh, file chứa cảnh)
  render_scenes.py <tmp> retrieve argue        vẽ thử vào <tmp>, ghép lưới <tmp>/sheet.png để xem
  render_scenes.py <tmp> retrieve --install    vẽ, rồi ghi đè ảnh thật trong TOEIC/ (thẻ không phải sửa)
  render_scenes.py <tmp> --all [--install]     vẽ hết (khoảng 2 phút)

Tên cảnh: slug (vocabulary-<slug>.webp), hoặc một phần đường dẫn khi slug trùng ("Part 7/2024/assets/vocabulary-argue").
"""
import functools
import glob
import importlib.util
import os
import shutil
import sys
import traceback
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "..", "scenes")
sys.path[:0] = [SCENES, HERE]
sys.dont_write_bytecode = True
import props  # noqa: E402

LOG = []
_who = props.who


def who(c, name, x, y, h, *a, **k):
    """who() của props, thêm bước ghi lại tay/đầu bị mép khung cắt."""
    f = _who(c, name, x, y, h, *a, **k)
    if getattr(c, "_tf", None) is None and not getattr(c, "tf", None):
        u = f["u"]
        for q, (hx, hy) in zip("LR", f["hands"]):
            if hx < 2.2 * u or hx > 800 - 2.2 * u or hy < 1.5 * u:
                LOG.append("tay %s.%s (%d,%d)" % (name, q, hx, hy))
        if f["top"][1] < 2:
            LOG.append("đầu %s (%d)" % (name, f["top"][1]))
    return f


props.who = who


@functools.lru_cache(None)
def load():
    """(cảnh theo đường dẫn ảnh, file chứa cảnh); tiến trình con tự nạp lại một lần"""
    import common
    where = {}
    for p in sorted(glob.glob(os.path.join(SCENES, "*.py"))):
        n = os.path.basename(p)[:-3]
        if n == "common":
            continue
        old = set(common.SC)
        sp = importlib.util.spec_from_file_location("scene_" + n, p)
        sp.loader.exec_module(importlib.util.module_from_spec(sp))
        where.update({k: n + ".py" for k in set(common.SC) - old})
    return common.SC, where


def vault():
    """thư mục TOEIC/ nằm cạnh base/"""
    d = os.path.realpath(HERE)
    while d != "/":
        if os.path.isdir(os.path.join(d, "TOEIC")):
            return os.path.join(d, "TOEIC")
        d = os.path.dirname(d)
    sys.exit("không thấy thư mục TOEIC/")


def go(job):
    path, out, tmp = job
    LOG.clear()
    try:
        c = props.Toon("flat")
        load()[0][path](c)
        c.finish(out, preview_dir=tmp)
    except Exception:
        return path, traceback.format_exc(limit=-2), []
    return path, None, list(LOG)


def sheet(files, out, cols=4, w=460):
    from PIL import Image, ImageDraw
    rows = -(-len(files) // cols)
    im = Image.new("RGB", (cols * w, rows * (w * 3 // 4 + 18)), "white")
    d = ImageDraw.Draw(im)
    for i, (n, p) in enumerate(files):
        x, y = i % cols * w, i // cols * (w * 3 // 4 + 18)
        im.paste(Image.open(p).convert("RGB").resize((w - 6, (w - 6) * 3 // 4)), (x + 3, y))
        d.text((x + 6, y + w * 3 // 4), n, fill="black")
    im.save(out)


def main(argv):
    flags = {a for a in argv if a.startswith("--")}
    args = [a for a in argv if not a.startswith("--")]
    SC, where = load()
    if "--list" in flags:
        for p in sorted(SC):
            if not args or args[0].lower() in p.lower():
                print(p, "<-", where[p])
        return
    if not args or not (args[1:] or "--all" in flags):
        sys.exit(__doc__)
    tmp = args[0]
    os.makedirs(tmp, exist_ok=True)
    todo = sorted(SC) if "--all" in flags else []
    for a in args[1:]:
        hit = [p for p in SC if p.endswith("/vocabulary-%s.webp" % a)] or [p for p in SC if a in p]
        if not hit:
            sys.exit("không có cảnh: " + a)
        todo += [p for p in hit if p not in todo]
    jobs = [(p, os.path.join(tmp, p.replace("/", "__")), tmp) for p in todo]
    with Pool() as pool:
        res = pool.map(go, jobs, chunksize=1)
    ok = []
    for (p, out, _), (_, err, log) in zip(jobs, res):
        if err:
            print("LỖI", p, "\n", err)
        else:
            ok.append((p, out))
        if log:
            print("sát mép:", p, "|", "; ".join(log))
    for k in range(0, len(ok), 24):
        sheet(ok[k:k + 24], os.path.join(tmp, "sheet%s.png" % (k // 24 or "")))
    if "--install" in flags:
        T = vault()
        for p, out in ok:
            shutil.copyfile(out, os.path.join(T, p))
    print(len(ok), "/", len(jobs), "cảnh", "đã ghi vào TOEIC/" if "--install" in flags else "vẽ thử trong " + tmp)


if __name__ == "__main__":
    main(sys.argv[1:])
