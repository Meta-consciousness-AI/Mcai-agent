# -*- coding: utf-8 -*-
"""防回归：仓库里不得出现硬编码的凭据。

来源：GitHub issue #1（2026-11-20 由陌生用户 ThiefMaster 报告，12-02 处置）。
此前有两处真实令牌被提交进公开仓库：
`tools/daily_signal.py` 的用量接口令牌、`tools/verify_tunnel.py` 的临时隧道令牌。
两者都已改为从环境变量或凭据库读取。

这个测试用「形状匹配」兜底，宁可偶尔误报，也不要再漏一次。
被豁免的只有测试夹具（如 `test-token-123`）与文档里的占位写法（`--token <令牌>`）。
"""
import os
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 扫描范围：源码与脚本。文档不扫（示例写法多，误报率高），靠人工与工作原则约束。
SUFFIXES = {".py", ".ps1", ".cmd", ".json", ".toml", ".yml", ".yaml"}
SKIP_DIRS = {
    ".git", ".build", ".tmp-zstd", "__pycache__", "node_modules",
    "dist", "dist_pkg", "backups", "data", "corpus", "content",
}
SKIP_FILES = {
    "tests/test_security.py",        # 夹具 "test-token-123"
    "tests/test_no_leaked_secrets.py",  # 本文件自身含示例写法
}

# KEY = "值"，值长度 ≥16，且不以 < 开头（占位符写法一律放行）
PATTERN = re.compile(
    r"""(?ix)
    \b(?:token|secret|api[_-]?key|apikey|password|passwd|bearer)\b
    \s*[=:]\s*
    (?P<q>['"]) (?P<val>[^'"\s]{16,}) (?P=q)
    """
)


def _iter_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            rel = path.relative_to(ROOT).as_posix()
            if rel in SKIP_FILES:
                continue
            if path.suffix.lower() not in SUFFIXES:
                continue
            yield rel, path


class TestNoLeakedSecrets(unittest.TestCase):
    def test_no_literal_credentials_in_source(self):
        hits = []
        for rel, path in _iter_files():
            try:
                text = path.read_text(encoding="utf-8")
            except Exception:
                continue
            for lineno, line in enumerate(text.splitlines(), 1):
                m = PATTERN.search(line)
                if not m:
                    continue
                val = m.group("val")
                if val.startswith("<"):        # 占位写法，如 <令牌>
                    continue
                if val.lower().startswith(("os.environ", "process.env", "env:")):
                    continue
                hits.append(f"{rel}:{lineno}")
        self.assertEqual(hits, [], "疑似硬编码凭据（改为环境变量或凭据库读取）：" + ", ".join(hits))


if __name__ == "__main__":
    unittest.main()
