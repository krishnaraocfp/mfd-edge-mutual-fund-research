from __future__ import annotations
import re
import pandas as pd
import requests
import streamlit as st

DIRECTORY_URL = "https://api.mfapi.in/mf"
DEBT_PATTERNS = [
    r"\bovernight\b", r"\bliquid\b", r"\bmoney market\b",
    r"\bultra short\b", r"\blow duration\b", r"\bshort duration\b",
    r"\bmedium duration\b", r"\blong duration\b", r"\bdynamic bond\b",
    r"\bcorporate bond\b", r"\bcredit risk\b", r"\bbanking and psu\b",
    r"\bgilt\b", r"\bfloater\b", r"\bfixed maturity\b", r"\bdebt fund\b"
]
EXCLUDE_PATTERNS = [r"\bdirect\b", r"\bidcw\b", r"\bdividend\b", r"\bbonus\b",
                    r"\bclose ended\b", r"\bclosed ended\b", r"\binterval fund\b"]

def _norm(text):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", str(text or "").lower())).strip()

def _amc(name):
    known = ["Aditya Birla Sun Life","Axis","Bajaj Finserv","Bandhan","Canara Robeco",
             "DSP","Edelweiss","Franklin Templeton","HDFC","HSBC","ICICI Prudential",
             "Invesco","Kotak Mahindra","Mirae Asset","Motilal Oswal","Navi",
             "Nippon India","PGIM India","quant","Quantum","SBI","Tata","UTI",
             "WhiteOak Capital","Zerodha"]
    n = _norm(name)
    for item in sorted(known, key=len, reverse=True):
        if n.startswith(_norm(item)):
            return item
    return "Unverified"

def classify(code, name):
    raw, n = str(name or "").strip(), _norm(name)
    plan = "Regular" if re.search(r"\bregular\b", n) else ("Direct" if re.search(r"\bdirect\b", n) else "Unknown")
    option = "Growth" if re.search(r"\bgrowth\b", n) else ("IDCW/Other" if re.search(r"\bidcw\b|\bdividend\b|\bbonus\b", n) else "Unknown")
    if any(re.search(p, n) for p in DEBT_PATTERNS):
        status, reason, category = "EXCLUDE", "Debt-category name pattern", "Debt"
    elif any(re.search(p, n) for p in EXCLUDE_PATTERNS):
        status, reason, category = "EXCLUDE", "Direct, IDCW, bonus or closed/interval pattern", "Unclassified"
    else:
        status, reason, category = "REVIEW", "Verify category and open-ended status against authoritative metadata", "Unclassified"
        category_hints = [
            ("Hybrid", r"hybrid|balanced advantage|dynamic asset allocation|equity savings|arbitrage|multi asset"),
            ("Gold", r"gold"), ("Silver", r"silver"), ("REIT/InvIT", r"reit|invit"),
            ("Index", r"index|nifty|sensex"), ("Fund of Funds", r"fund of funds|\bfof\b"),
            ("Equity", r"equity|large cap|mid cap|small cap|flexi cap|multi cap|value|contra|focused|elss|sectoral|thematic")
        ]
        for label, pattern in category_hints:
            if re.search(pattern, n):
                category = label
                break
    return {
        "schemeCode": code, "schemeName": raw, "amc_name": _amc(raw),
        "plan": plan, "option": option, "category_hint": category,
        "structure": "Unknown", "mapping_status": status, "mapping_reason": reason,
        "source": "MFAPI discovery directory; candidate screening only"
    }

@st.cache_data(ttl=21600, show_spinner="Fetching scheme directory...")
def load_scheme_directory():
    response = requests.get(DIRECTORY_URL, timeout=45,
                             headers={"User-Agent":"MFD-Edge-Research-Portal/1.0"})
    response.raise_for_status()
    payload = response.json()
    frame = pd.DataFrame(payload)
    if frame.empty or not {"schemeCode","schemeName"}.issubset(frame.columns):
        raise ValueError("Unexpected scheme directory format")
    frame["schemeCode"] = pd.to_numeric(frame["schemeCode"], errors="coerce")
    frame = frame.dropna(subset=["schemeCode"]).drop_duplicates("schemeCode")
    return frame

def evaluate_directory(frame):
    return pd.DataFrame([classify(row.schemeCode, row.schemeName)
                         for row in frame[["schemeCode","schemeName"]].itertuples(index=False)])

def refresh_scheme_directory():
    load_scheme_directory.clear()
