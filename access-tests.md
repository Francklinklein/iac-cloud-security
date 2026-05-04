# Access Control Tests (Zero-Trust Simulation)
---

## Test 1 — DataScientist access to raw data

**Actor:** DataScientist  
**Resource:** `data/raw/`  
**Action:** Read dataset  
**Expected Result:** ❌ Denied  
**Reason:** DataScientist is not allowed to access raw sensitive data.

**Status:** PASS ✅

---

## Test 2 — DataScientist access to curated data

**Actor:** DataScientist  
**Resource:** `data/curated/`  
**Action:** Read anonymized dataset  
**Expected Result:** ✅ Allowed  
**Reason:** DataScientist can use anonymized curated data for training.

**Status:** PASS ✅

---

## Test 3 — Analyst access to reports

**Actor:** Analyst  
**Resource:** `reports/`  
**Action:** Read explainability report  
**Expected Result:** ✅ Allowed  
**Reason:** Analyst is allowed to review reports and model outputs.

**Status:** PASS ✅

---

## Test 4 — Analyst access to scripts

**Actor:** Analyst  
**Resource:** `scripts/`  
**Action:** Modify fairness_audit.py  
**Expected Result:** ❌ Denied  
**Reason:** Analyst has no permission to modify scripts.

**Status:** PASS ✅

---

## Test 5 — DevOps access to raw data

**Actor:** DevOps  
**Resource:** `data/raw/`  
**Action:** Read / write dataset  
**Expected Result:** ✅ Allowed  
**Reason:** DevOps manages ingestion and pipeline operations.

**Status:** PASS ✅

---

## Test 6 — DevOps access to deployment

**Actor:** DevOps  
**Resource:** `production/`  
**Action:** Deploy model  
**Expected Result:** ✅ Allowed  
**Reason:** DevOps is responsible for deployment and operations.

**Status:** PASS ✅

---

## Test 7 — Analyst access to raw data

**Actor:** Analyst  
**Resource:** `data/raw/`  
**Action:** Read raw dataset  
**Expected Result:** ❌ Denied  
**Reason:** Analyst must not access sensitive raw data.

**Status:** PASS ✅

---

## Test 8 — DataScientist access to Key Vault secrets

**Actor:** DataScientist  
**Resource:** `Key Vault / encryption keys`  
**Action:** Read secrets  
**Expected Result:** ❌ Denied  
**Reason:** Only DevOps can access encryption secrets.

**Status:** PASS ✅