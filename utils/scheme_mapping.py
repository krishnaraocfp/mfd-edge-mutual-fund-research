import re
from difflib import SequenceMatcher

def _norm(value):
    value = re.sub(r"\b(mutual fund|fund|scheme)\b", " ", str(value or "").lower())
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", value)).strip()

def search_schemes(frame, query, limit=50):
    if frame.empty:
        return frame.head(0)
    if not query.strip():
        return frame.head(limit)
    q = _norm(query)
    names = frame["schemeName"].fillna("").astype(str).map(_norm)
    amcs = frame["amc_name"].fillna("").astype(str).map(_norm)
    mask = names.str.contains(re.escape(q), na=False) | amcs.str.contains(re.escape(q), na=False)
    found = frame.loc[mask].copy()
    if not found.empty:
        found["match_score"] = 1.0
        return found.head(limit)
    scores = [(idx, max(SequenceMatcher(None,q,n).ratio(),
                        SequenceMatcher(None,q,a).ratio()*0.9))
              for idx,n,a in zip(frame.index,names,amcs)]
    scores.sort(key=lambda x:x[1], reverse=True)
    ids = [i for i,s in scores[:limit] if s >= 0.35]
    out = frame.loc[ids].copy()
    out["match_score"] = [dict(scores)[i] for i in ids]
    return out.sort_values("match_score", ascending=False)
