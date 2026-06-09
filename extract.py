import json, re
from openpyxl import load_workbook

wb = load_workbook(r"C:\Users\vanta\Documents\gilad\che\DATABASE TOX CHE NEW.xlsx", read_only=True, data_only=True)
ws = wb.active

def clean(v):
    if v is None: return ""
    return str(v).strip()

def norm_institution(v):
    v = v.upper().strip()
    if v in ("ICHILOV", "ICHILOV HOSPITAL", "SOURASKY"): return "ICHILOV"
    if v in ("HADASSA", "HADASSAH", "HADASSA EIN KEREM", "HADASSAH EIN KEREM"): return "HADASSAH"
    if v in ("SHEBA", "SHEBA TEL HASHOMER"): return "SHEBA"
    if v in ("RAMBAM", "RAMBAM HAIFA"): return "RAMBAM"
    if v in ("BEILINSON", "RABIN BEILINSON", "RABIN"): return "RABIN"
    if v == "KAPLAN": return "KAPLAN"
    if v in ("SOROKA", "SOROKA BEERSHEVA"): return "SOROKA"
    if v in ("MEIR", "MEIR KFAR SABA"): return "MEIR"
    if v in ("BNAI ZION", "BNEI ZION"): return "BNAI ZION"
    if v in ("WOLFSON",): return "WOLFSON"
    if v in ("SCHNEIDER",): return "SCHNEIDER"
    if v in ("HASHARON",): return "HASHARON"
    if v in ("ZEFAT", "ZIFV", "ZEFAD"): return "ZEFAT"
    if v == "": return "OTHER"
    return v

def norm_reason(v):
    v = v.upper().strip()
    if v in ("SUICIDE", "SUICIDAL"): return "SUICIDE"
    if v in ("SUICIDAL ATTEMPT", "SUICIDAL ATEMPT", "SUICIDAL  ATTEMPT"): return "SUICIDAL ATTEMPT"
    if v in ("ACCIDENTAL", "ACCIDENTAL POISONING"): return "ACCIDENTAL"
    if v in ("DRUG ABUSE", "ABUSE"): return "DRUG ABUSE"
    if v in ("IATROGENIC",): return "IATROGENIC"
    if v == "": return "OTHER"
    return v

def norm_admission(v):
    v = v.upper().strip()
    if v in ("DISCHARGE", "DISCHARGED"): return "DISCHARGE"
    if v in ("WARD",): return "WARD"
    if v in ("ICU", "ICU ADMISSION"): return "ICU"
    if v in ("NO ADMISSION", "NO  ADMISSION"): return "NO ADMISSION"
    if v in ("DEATH",): return "DEATH"
    if v in ("OBSERVATION",): return "OBSERVATION"
    if v == "": return "OTHER"
    return v

def norm_initial_call(v):
    v = v.upper().strip()
    if v in ("ADULT ER", "ADULT E.R", "ADULT E.R.", "ER"): return "ADULT ER"
    if v in ("PEM", "PED EM", "PEDIATRIC EM"): return "PEM"
    if v in ("WARD",): return "WARD"
    if v in ("ICU",): return "ICU"
    if v in ("OPD", "OUTPATIENT"): return "OPD"
    if v == "": return "OTHER"
    return v

def norm_clinical(v):
    v = v.strip()
    if not v: return "UNKNOWN"
    u = v.upper()
    if "ASYMP" in u: return "ASYMPTOMATIC"
    if "DROWSI" in u: return "DROWSINESS"
    if "COMA" in u: return "COMA"
    if "SYMPATH" in u: return "SYMPATHICOMIMETIC"
    if "SEROTON" in u: return "SEROTONIN SYNDROME"
    if "LOCAL TISSUE" in u or "TISSUE INJUR" in u: return "LOCAL TISSUE INJURY"
    if "BURN" in u: return "BURNS"
    if "ALTERED MENTAL" in u or "AMS" == u: return "ALTERED MENTAL STATUS"
    if "VOMIT" in u: return "VOMITING"
    if "HYPOVENTI" in u: return "HYPOVENTILATION"
    if "LONG QT" in u or "PROLONGED QT" in u: return "QT PROLONGATION"
    if "WIDE QRS" in u: return "WIDE QRS"
    if "WHEEZ" in u: return "WHEEZING"
    if "DIARR" in u: return "DIARRHEA"
    if "TACHY" in u: return "TACHYCARDIA"
    if "BRADY" in u: return "BRADYCARDIA"
    if "HYPO" in u and "TENSION" in u: return "HYPOTENSION"
    if "HYPER" in u and "TENSION" in u: return "HYPERTENSION"
    if "SEIZURE" in u or "CONVUL" in u: return "SEIZURES"
    if "SEDATION" in u or "SEDATED" in u: return "SEDATION"
    if "AGITAT" in u: return "AGITATION"
    if "RASH" in u or "URTI" in u: return "SKIN REACTION"
    if "RESPIR" in u: return "RESPIRATORY ISSUES"
    if "COAGUL" in u or "BLEED" in u: return "COAGULOPATHY"
    return v.upper()

def norm_antidote(v):
    v = v.upper().strip()
    if not v or v == "NO": return "NONE"
    if "NALOXONE" in v: return "NALOXONE"
    if "ACETYLCYSTEINE" in v or "NAC" == v: return "N-ACETYLCYSTEINE"
    if "FLUMAZENIL" in v: return "FLUMAZENIL"
    if "DIAZEPAM" in v: return "DIAZEPAM"
    if "ANTIVENOM" in v: return "ANTIVENOM"
    if "BICARBONATE" in v: return "SODIUM BICARBONATE"
    if "ATROPINE" in v: return "ATROPINE"
    if "THIAMINE" in v or "VITAMIN B1" in v: return "THIAMINE"
    if "VITAMIN K" in v or "PHYTONAD" in v: return "VITAMIN K"
    if "PYRIDOXINE" in v or "VITAMIN B6" in v: return "PYRIDOXINE"
    if "GLUCAGON" in v: return "GLUCAGON"
    if "METHYLENE" in v: return "METHYLENE BLUE"
    if "PRALIDOXIME" in v or "OBIDOXIME" in v: return "OXIMES"
    if "DEFEROXAMINE" in v: return "DEFEROXAMINE"
    if "DIGIBIND" in v or "DIGIFAB" in v or "DIGOXIN FAB" in v: return "DIGOXIN FAB"
    if "PHYSOSTIGMINE" in v: return "PHYSOSTIGMINE"
    if "HYDROXOCOBALAMIN" in v or "CYANOKIT" in v: return "HYDROXOCOBALAMIN"
    if "CALCIUM" in v: return "CALCIUM"
    if "GLUCOCARPIDASE" in v: return "GLUCARPIDASE"
    if "DANTROLENE" in v: return "DANTROLENE"
    if "LEVOCARNITINE" in v or "CARNITINE" in v: return "CARNITINE"
    return v

def norm_other_treatment(v):
    v = v.upper().strip()
    if not v: return "NONE"
    # Normalize spelling variants
    v = v.replace("DYALISIS","DIALYSIS").replace("DIALSYS","DIALYSIS").replace("OBSERVATOIN","OBSERVATION")
    return v

def norm_tox_bedside(v):
    v = v.upper().strip()
    if not v: return "UNKNOWN"
    if v == "NO": return "NO"
    if v == "YES": return "YES"
    if "WARD" in v: return "WARD"
    if "ICU" in v: return "ICU"
    return v

def age_range(v):
    try:
        age = int(float(str(v).strip()))
        if age < 0: return None
        if age < 2: return "0-1"
        if age < 5: return "2-4"
        if age < 10: return "5-9"
        if age < 18: return "10-17"
        if age < 25: return "18-24"
        if age < 35: return "25-34"
        if age < 45: return "35-44"
        if age < 55: return "45-54"
        if age < 65: return "55-64"
        if age < 75: return "65-74"
        return "75+"
    except:
        return None

records = []
skipped = 0

for i, row in enumerate(ws.iter_rows(min_row=2, values_only=True)):
    def col(n): return clean(row[n]) if len(row) > n else ""
    raw_date = col(1)   # col B = OTHERS (date)
    sex      = col(3).upper()
    init_call= col(4)
    inst     = col(5)
    age_raw  = col(6)
    tox_type = col(8).upper()
    reason   = col(9)
    clin_man = col(10)
    antidote = col(11)
    other_tx = col(12)
    tox_bed  = col(13)
    admission= col(14)

    # Parse date
    ym = None
    year = None
    date_str = ""
    if raw_date:
        m = re.search(r'(\d{4})-(\d{2})-(\d{2})', raw_date)
        if not m:
            m = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', raw_date)
            if m:
                ym = {"y": int(m.group(3)), "m": int(m.group(2))}
                year = int(m.group(3))
                date_str = m.group(3)+"-"+m.group(2).zfill(2)+"-"+m.group(1).zfill(2)
        if m and "-" in raw_date:
            ym = {"y": int(m.group(1)), "m": int(m.group(2))}
            year = int(m.group(1))
            date_str = raw_date[:10]

    if year is None or year < 2018 or year > 2026:
        skipped += 1
        continue

    records.append({
        "date": date_str,
        "ym": ym,
        "year": year,
        "sex": sex if sex in ("MALE","FEMALE") else "OTHER",
        "institution": norm_institution(inst),
        "age": age_raw,
        "ageRange": age_range(age_raw),
        "toxinType": tox_type if tox_type and tox_type != "?" else "OTHER",
        "reason": norm_reason(reason),
        "clinicalMan": norm_clinical(clin_man),
        "antidote": norm_antidote(antidote),
        "otherTreatment": norm_other_treatment(other_tx),
        "toxBedside": norm_tox_bedside(tox_bed),
        "admission": norm_admission(admission),
        "initialCall": norm_initial_call(init_call),
    })

wb.close()
print(f"Records: {len(records)}, skipped: {skipped}")

# Show sample distributions for new fields
for field in ("initialCall","clinicalMan","antidote","otherTreatment","toxBedside","ageRange"):
    from collections import Counter
    c = Counter(r[field] for r in records if r[field])
    print(f"\n--- {field} (top 10) ---")
    for val, cnt in c.most_common(10):
        print(f"  {val}: {cnt}")

with open(r"C:\Users\vanta\Documents\gilad\che\data_clean.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, separators=(',',':'))

print(f"\nSaved {len(records)} records to data_clean.json")
