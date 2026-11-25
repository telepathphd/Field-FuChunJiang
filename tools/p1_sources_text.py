# -*- coding: utf-8 -*-
"""P1.2b 把已转换的 docx 文本与系统图转写落到 kb/sources/SRC-xxx/text.md。

两类来源：
- document：raw/extracted/model_dev_list 下的 .docx（现场用 Word 另存），python-docx 抽取的 md 在 raw/extracted/text/
- transcription：raw/.../3#炉系统图/ 下的 .md/.yaml（用户做的 Agent 友好转写），直接复制正文
"""
from __future__ import annotations
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT = ROOT / "raw" / "extracted" / "text"
KB_SRC = ROOT / "kb" / "sources"


def main() -> int:
    txt = (ROOT / "kb" / "registry" / "sources.yaml").read_text(encoding="utf-8")
    sources = json.loads(txt.split("\n", 2)[2])["sources"]
    written = []
    for s in sources:
        p = ROOT / s["path"]
        if s["kind"] == "document" and s["path"].lower().endswith(".docx"):
            md = TEXT / (os.path.splitext(os.path.basename(s["path"]))[0] + ".md")
            if not md.exists():
                continue
            body = md.read_text(encoding="utf-8")
            note = "转换：用户用 Word 另存 .docx，python-docx 抽取段落与表格；原 .doc 为老式 WPS 二进制，Word COM 打不开。"
        elif s["kind"] == "transcription":
            if not p.exists():
                continue
            body = p.read_text(encoding="utf-8", errors="replace")
            if "DXF" in body[:600] and "矢量" in body[:600]:
                note = ("转换：DWG（AutoCAD 2000/AC1015）经 AutoCAD 2026 accoreconsole 的 DXFOUT 转 DXF，"
                        "再用 ezdxf 取 TEXT/MTEXT/ATTRIB 矢量文本（块内文本递归展开）；不是 OCR，字符原样保留，"
                        "单位与含义的推定见对应断言的 note。")
            elif "snapshots:" in body or "DCS" in body:
                note = ("转换：用户把 DCS 监控画面做成结构化转写（YAML/JSON + Markdown 表）；"
                        "数值是画面读数，未经 DCS 点表复核，断言一律 待核。")
            else:
                note = "转换：用户把系统图做成结构化转写（Markdown/YAML + Mermaid）；数值来自图纸 OCR，标 [待核对] 处需回原图。"
        else:
            continue
        dst = KB_SRC / s["id"] / "text.md"
        dst.parent.mkdir(parents=True, exist_ok=True)
        header = ("# %s\n\n> 来源 %s：%s\n> SHA256 %s（%d B）\n> %s\n"
                  "> 定位：章节标题（如 §2 核心设备与烟风参数）+ 原文行号。\n\n"
                  % (os.path.basename(s["path"]), s["id"], s["path"], s["sha256"], s["bytes"], note))
        dst.write_text(header + body, encoding="utf-8")
        written.append({"src": s["id"], "kind": s["kind"], "chars": len(body)})
    print(json.dumps(written, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
