#!/usr/bin/env python3
"""Standalone Zero-CAIN-Import Offline Verifier for RSI-HO-6 (python3 -I)."""
import hashlib, json, math, pathlib, statistics as st, subprocess, sys

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def merkle(hs):
    lv = [hashlib.sha256(b"\x00" + bytes.fromhex(h)).digest() for h in hs]
    while len(lv) > 1:
        lv = [hashlib.sha256(b"\x01" + lv[i] + lv[i+1]).digest() if i+1 < len(lv) else lv[i] for i in range(0, len(lv), 2)]
    return lv[0].hex()

def verify_tsr(d, t):
    if not (d.exists() and t.exists()): return False
    r = subprocess.run(["openssl","ts","-verify","-data",str(d),"-in",str(t),"-CAfile","/etc/ssl/certs/ca-certificates.crt"], capture_output=True, text=True)
    return "Verification: OK" in (r.stdout + r.stderr)

def verify_ed(pub, msg, sig):
    if not (pub.exists() and msg.exists() and sig.exists()): return False
    r = subprocess.run(["openssl","pkeyutl","-verify","-pubin","-inkey",str(pub),"-rawin","-in",str(msg),"-sigfile",str(sig)], capture_output=True, text=True)
    return r.returncode == 0 and "Signature Verified Successfully" in (r.stdout + r.stderr)

def paired(a, b):
    d = [x - y for x, y in zip(a, b)]
    m = st.fmean(d); sd = st.stdev(d); se = sd / math.sqrt(len(d))
    t = m / se if se > 1e-12 else (math.inf if m > 0 else (-math.inf if m < 0 else 0.0))
    p1 = 0.5 * math.erfc(t / math.sqrt(2)) if math.isfinite(t) else (0.0 if m > 0 else 1.0)
    return m, p1

def holm(pm):
    it = sorted(pm.items(), key=lambda kv: kv[1]); n = len(it); out = {}; rm = 0.0
    for r, (k, p) in enumerate(it):
        rm = max(rm, min(1.0, p * (n - r))); out[k] = rm
    return out

def main():
    pkg = pathlib.Path(sys.argv[1])
    chks = []
    def chk(n, ok, det=""):
        chks.append(bool(ok))
        print(f"{'PASS' if ok else 'FAIL'} {n}" + (f" ({det})" if det else ""))
    pre_p, res_p = pkg / "RSI_HO6_PREREGISTRATION.json", pkg / "RSI_HO6_RESULTS.json"
    chk("RFC 3161 timestamp verifies", verify_tsr(pre_p, pkg / "RSI_HO6_PREREGISTRATION.tsr"))
    pre, res = json.loads(pre_p.read_text()), json.loads(res_p.read_text())
    chk("prereg SHA-256 matches", res["prereg_sha256"] == sha(pre_p))
    seeds = pre["seeds"]; by = {}
    for r in res["raw_rows"]: by.setdefault(r["arm"], {})[r["seed"]] = r
    comp = set(by) == set(pre["arms"]) and all(sorted(by[a]) == sorted(seeds) for a in pre["arms"])
    chk("all 6 arms x 24 seeds present once", comp)
    if comp:
        v = lambda a, k: [by[a][s][k] for s in seeds]
        m1, p1 = paired(v("Q_STAR_VAL_V5_POOL", "unseen_5dom_solve"), v("LEVEL3_STATIC_Q1", "unseen_5dom_solve"))
        _, p2 = paired(v("Q_STAR_VAL_V4_POOL", "unseen_5dom_solve"), v("LEVEL3_STATIC_Q1", "unseen_5dom_solve"))
        _, p3 = paired(v("Q_STAR_VAL_V5_POOL", "unseen_5dom_solve"), v("LEVEL4_V4_TRAIN_SPECIALIST", "unseen_5dom_solve"))
        _, p4 = paired(v("Q_STAR_VAL_V5_POOL", "unseen_5dom_solve"), v("LEVEL2_STATIC_Q0", "unseen_5dom_solve"))
        _, p5 = paired(v("Q_STAR_VAL_V5_POOL", "unseen_5dom_solve"), v("COMPUTE_MATCHED_UNIVERSAL_NONREC", "unseen_5dom_solve"))
        ha = holm({"H1": p1, "H2": p2, "H3": p3, "H4": p4, "H5": p5})
        rq1 = st.fmean(v("Q_STAR_VAL_V5_POOL", "full_ops")) / st.fmean(v("LEVEL3_STATIC_Q1", "full_ops"))
        fp = sum(v("Q_STAR_VAL_V5_POOL", "false_positives"))
        chk("H1 Q*_val_V5 - Q1 recomputed", abs(res["hypotheses_holm_corrected"]["H1_PRIMARY_QVAL_V5_vs_Q1"]["mean"] - round(m1, 6)) < 1e-5, f"diff={m1:+.4f}, ops={rq1:.3f}x")
        chk("0 false positives recomputed", fp == 0)
        exp = "RSI_HO6_SUPPORTED" if (m1 >= 0.03 and ha["H1"] < 0.05 and rq1 <= 1.10 and fp == 0) else "RSI_HO6_NOT_SUPPORTED"
        chk("verdict matches exact decision rule", res["verdict"] == exp, f"expected={exp}")
    mm = json.loads((pkg / "MERKLE_MANIFEST.json").read_text())
    leaf_ok = all(sha(pkg / e["path"]) == e["sha256"] for e in mm["files"])
    chk("RFC 6962 Merkle root verified", leaf_ok and merkle([e["sha256"] for e in mm["files"]]) == mm["merkle_root"])
    chk("Ed25519 signature verified", verify_ed(pkg / "SIGNING_PUBLIC_KEY.pem", pkg / "MERKLE_MANIFEST.json", pkg / "MERKLE_MANIFEST.json.sig"))
    print(f"OVERALL: {'PASS' if all(chks) else 'FAIL'} ({sum(chks)}/{len(chks)})")
    sys.exit(0 if all(chks) else 1)

if __name__ == "__main__":
    main()
