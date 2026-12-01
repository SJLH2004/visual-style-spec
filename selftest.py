#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Self-test：确认这份视觉规范可以安全公开、且结构完整。

检查：
  1. SKILL.md 有完整 frontmatter（name / description / whenToUse）
  2. 必备章节都在
  3. README 存在并链接到 SKILL.md
  4. 没有混入个人路径 / 身份信息
"""
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
REQUIRED_SECTIONS = [
    "## 一、三类可用画面风格",
    "## 二、修图倾向",
    "## 三、配色",
    "## 四、创意载体偏好",
    "## 五、明确要避免的",
    "## 六、使用方式",
]
FORBIDDEN = ["时间轮回", "许志源", "湖南软件", "C:\\Users\\", "E:\\", "F:\\"]

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

failures = []


def check(name, fn):
    try:
        fn()
    except Exception as exc:  # noqa: BLE001
        failures.append(name)
        print("  FAIL  %s" % name)
        print("        %s" % exc)
    else:
        print("  PASS  %s" % name)


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def skill_text():
    with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as fh:
        return fh.read()


def main():
    print("visual-style-spec self-test")
    print()

    def t_frontmatter():
        text = skill_text()
        require(text.startswith("---"), "SKILL.md 没有 frontmatter")
        head = text.split("---")[1]
        for key in ("name:", "description:", "whenToUse:"):
            require(key in head, "frontmatter 缺 %s" % key)
        require("name: visual-style-spec" in head, "name 不匹配")

    def t_sections():
        text = skill_text()
        missing = [s for s in REQUIRED_SECTIONS if s not in text]
        require(not missing, "缺章节: %s" % missing)
        # 三类风格必须都写到
        for style in ("反精致真实感", "伦勃朗", "纯黑单线工艺蓝图"):
            require(style in text, "缺风格: %s" % style)

    def t_readme():
        readme = os.path.join(ROOT, "README.md")
        require(os.path.isfile(readme), "缺 README.md")
        body = open(readme, encoding="utf-8").read()
        require("SKILL.md" in body, "README 未链接 SKILL.md")

    def t_no_personal():
        for name in ("SKILL.md", "README.md"):
            body = open(os.path.join(ROOT, name), encoding="utf-8").read()
            bad = [p for p in FORBIDDEN if p in body]
            require(not bad, "%s 含个人路径/身份信息: %s" % (name, bad))

    check("frontmatter 完整", t_frontmatter)
    check("必备章节与三类风格齐全", t_sections)
    check("README 存在且链接 SKILL.md", t_readme)
    check("无个人路径 / 身份信息", t_no_personal)

    print()
    if failures:
        print("FAILED %d check(s): %s" % (len(failures), ", ".join(failures)))
        return 1
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
