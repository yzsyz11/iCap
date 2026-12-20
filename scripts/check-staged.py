#!/usr/bin/env python3
"""Check only indexed blobs. Never echo matched text or send it off-device."""
import os
import re
import subprocess
import sys
from pathlib import PurePosixPath

def git(*args):
    return subprocess.check_output(["git", *args])

rules = {
    "API 密钥或令牌": rb"(?:sk-[A-Za-z0-9_-]{18,}|gh[pousr]_[A-Za-z0-9]{24,}|github_pat_[A-Za-z0-9_]{24,}|AKIA[A-Z0-9]{16}|AIza[\w-]{30,}|xox[bpas]-[\w-]{18,})",
    "私钥": rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----",
    "本机路径": rb"/Us" rb"ers/[^/\s$<>]+/",
    "硬编码口令": rb"""(?im)\b(?:keychain_pw|api[_-]?key|password|token|access_token|secret|client_secret)["']?\s*[:=]\s*["'][^"'$\x5c\r\n]{6,}["']""",
    "带认证信息的网址": rb"https?://[^/\s:@]+:[^/\s@]+@",
}
patterns = {name: re.compile(rule) for name, rule in rules.items()}
private = {".netrc", ".npmrc", "id_rsa", "id_ed25519", ".env"}
extensions = (".keychain", ".keychain-db", ".p12", ".pfx", ".pem", ".p8",
              ".key", ".mobileprovision", ".provisionprofile", ".local.xcconfig", ".local.plist")

def scan(path, sha):
    p = PurePosixPath(path.lower())
    if (p.name in private or p.name.endswith(extensions) or ".secrets" in p.parts
        or (p.name.startswith(".env.") and p.name not in {".env.example", ".env.sample"})):
        yield "本地配置或签名材料"
        return
    if int(git("cat-file", "-s", sha)) > 25000000:
        yield "超过 25 MB，请先检查内容"
        return
    data = git("cat-file", "blob", sha)
    for name, pattern in patterns.items():
        match = pattern.search(data)
        if match:
            yield "{}（第 {} 行）".format(name, 1 + data.count(b"\n", 0, match.start()))

def main():
    issues = []
    for role in ["AUTHOR", "COMMITTER"]:
        if re.search(rb"@[^>]*\.local>", git("var", "GIT_"+role+"_IDENT"), re.I):
            issues.append("Git 身份包含本机域名，请设置隐私邮箱")
    fields = git("diff", "--cached", "--raw", "--no-abbrev", "--no-renames",
                 "--diff-filter=ACMT", "-z").split(b"\0")
    for header, raw in zip(fields[::2], fields[1::2]):
        _, mode, _, sha, _ = header.split()
        if mode == b"160000":
            continue
        path = os.fsdecode(raw)
        issues.extend(f"{path!r} · {message}" for message in scan(path, sha.decode()))
    if issues:
        print("已阻止提交，请检查暂存内容", *issues, sep="\n", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
