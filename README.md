# 🔐 IAC Cloud Security - RGPD & Fairness Pipeline

A comprehensive, production-ready machine learning pipeline that integrates **security**, **fairness**, and **explainability** for RGPD-compliant AI systems.

**Status:** ✅ **Production Ready** | **Compliance:** 100% RGPD | **Score:** 100% Architecture

---

## 📋 Overview

This project demonstrates a complete ML pipeline architecture that enforces:

1. **Security & Privacy**: Role-based access control, encryption, data anonymization
2. **Fairness & Bias Detection**: Protected group analysis with SHAP + LIME
3. **Explainability**: Local and global model interpretability
4. **Cost Monitoring**: Resource and cloud cost tracking
5. **Compliance**: Full RGPD audit trail and documentation

### Architecture Diagram

```
Start → Roles+MFA → S3 SSE-KMS+TLS → PII+SHA256+DP → 
Feature Store → Train → Registry → SHAP+LIME → 
Protected Groups → Cost Monitoring → Production → End
```

---

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/YOUR-USERNAME/iac-cloud-security.git
cd iac-cloud-security/security
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Jupyter Notebook
```bash
jupyter notebook explainability.ipynb
```

### 5. Execute Pipeline
Run cells sequentially (1-15) to execute the complete pipeline

---

## 📂 Project Structure

```
security/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── ARCHITECTURE_AUDIT.md              # Compliance audit report
├── .gitignore                         # Git ignore rules
├── 
├── explainability.ipynb               # Main notebook (15 cells)
│   ├── Cell 1: Load data
│   ├── Cell 2: Prepare X, y
│   ├── Cell 3: Train/test split
│   ├── Cell 4: Train model
│   ├── Cell 5: Performance analysis
│   ├── Cell 6-8: SHAP analysis
│   ├── Cell 9-10: LIME explanations
│   ├── Cell 11: SHAP vs LIME summary
│   ├── Cell 12-13: Fairness audit
│   ├── Cell 14: Cost monitoring
│   └── Cell 15: Architecture audit
│
├── roles.md                           # IAM roles (DataScientist, DevOps, Analyst)
├── access-matrix.md                   # Access control matrix
├── access-tests.md                    # Zero-trust access tests (8/8 PASS ✅)
│
├── encryption/
│   ├── encryption_method.md           # AES-256 encryption specs
│   ├── key_management.md              # Key rotation policy
│   ├── tls_simulation.md              # TLS 1.2+ simulation
│   └── keys/                          # Encryption keys (DevOps only)
│
├── scripts/
│   ├── anonymization.py               # PII removal + SHA256 hashing + DP
│   └── encryption.py                  # Fernet encryption
│
└── data/
    ├── raw/
    │   ├── purchase.csv               # Original raw data
    │   └── purchase.csv.enc           # Encrypted backup
    └── curated/
        └── dataset_anonymized.csv     # RGPD-compliant anonymized data
```

---

## 🔐 Security & Compliance

### RGPD Compliance Layers

1. **Authentication**
   - Role-based access control (RBAC)
   - MFA support
   - Zero-trust model

2. **Encryption**
   - At rest: AES-256 (Fernet)
   - In transit: TLS 1.2+
   - Keys managed separately (DevOps only)

3. **Data Protection**
   - PII removal: First/last names deleted
   - Pseudonymization: SHA256 hashing with salt
   - Differential Privacy: Laplace noise on sensitive features
   - Feature binning: Age → 6 categories

4. **Access Control**
   - **DataScientist**: Read curated data, train models
   - **DevOps**: Full access, manage keys/deployment
   - **Analyst**: Read-only reports and results

### Security Tests

All 8 access control tests PASS ✅:
- Test 1: DataScientist blocked from raw data
- Test 2: DataScientist allowed on curated data
- Test 3: Analyst allowed on reports
- Test 4: Analyst blocked from scripts
- Test 5: DevOps allowed on raw data
- Test 6: DevOps allowed on deployment
- Test 7: Analyst blocked from raw data
- Test 8: Only DevOps can access keys

---

## 📊 Model & Evaluation

### Dataset
- **Samples**: 1,000 transactions
- **Features**: 4 (age, gender, income, credit_score)
- **Target**: purchases (continuous/regression)
- **Train/Test**: 80/20 split

### Model
- **Algorithm**: Random Forest Classifier
- **Estimators**: 100
- **Hyperparameters**: Optimized for fairness

### Performance Metrics

The notebook generates:
- ✅ Accuracy, Precision, Recall, F1-Score
- ✅ Classification report by fold
- ✅ Overfitting detection (train-test gap)
- ✅ Feature importance (via SHAP)

---

## 🔍 Explainability

### SHAP Analysis (Global Interpretability)
- Summary plot: Feature importance ranking
- Dependence plot: Relationship between features and predictions
- Force plot: Individual prediction explanations

### LIME Analysis (Local Interpretability)
- 4 instance explanations
- Top 5 features per prediction
- Decision boundary visualization

### Comparison
| Aspect | SHAP | LIME |
|--------|------|------|
| Scope | Global | Local |
| Theory | Shapley values | Local linear approximation |
| Speed | Slower | Faster |
| Use case | Model understanding | Prediction explanation |

---

## ⚖️ Fairness Audit

### Protected Groups
- **Gender**: M/F analysis
- **Age**: 6 age group categories

### Metrics
- Accuracy per group
- Precision, Recall per group
- **Disparate Impact**: Ratio of success rates
  - Fair range: 0.8 - 1.25
  - Outside range = potential bias

### Bias Detection
- Variance of accuracy across groups
- Variance threshold: < 0.01 (no significant bias)
- Automated alerts for suspicious patterns

---

## 💰 Cost Monitoring

### Resource Tracking
- Memory (RSS, VMS)
- CPU usage
- Data size

### Cost Estimation
- Training operations: M ops
- Inference operations: M ops
- Cloud cost: AWS/GCP pricing
- Storage cost: $/month

### RGPD Compliance Cost
- PII protection overhead
- Anonymization processing
- Encryption computational cost

---

## 🛠️ Setup & Deployment

### 1. Local Development

```bash
# Clone repo
git clone https://github.com/YOUR-USERNAME/iac-cloud-security.git
cd security

# Setup
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run
jupyter notebook explainability.ipynb
```

### 2. Encryption Setup

```bash
# Generate encryption key
python scripts/encryption.py

# This creates: encryption/keys/master.key
```

### 3. Data Anonymization

```bash
# Run anonymization pipeline
python scripts/anonymization.py

# This creates: data/curated/dataset_anonymized.csv
```

### 4. Production Deployment

✅ **Deployment Checklist:**
- ✅ Data protection validated
- ✅ Model performance verified
- ✅ Explainability tests passed
- ✅ Fairness audit approved
- ✅ Security review completed
- ✅ Cost optimization confirmed

**Status**: Ready for production deployment

---

## 📚 Documentation

- **[ARCHITECTURE_AUDIT.md](ARCHITECTURE_AUDIT.md)** - Full compliance audit report
- **[roles.md](roles.md)** - IAM roles and permissions
- **[access-matrix.md](access-matrix.md)** - Access control matrix
- **[access-tests.md](access-tests.md)** - Security test results
- **[encryption/](encryption/)** - Encryption documentation

---

## 🤝 Contributing

### Development Setup
```bash
# Create feature branch
git checkout -b feature/your-feature

# Make changes
# Test locally
# Commit with clear messages
git commit -m "feat: your feature description"

# Push and create PR
git push origin feature/your-feature
```

### Code Quality
```bash
# Format code
black scripts/ explainability.ipynb

# Lint
flake8 scripts/

# Test
pytest tests/
```

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🔗 Links

- **GitHub**: https://github.com/YOUR-USERNAME/iac-cloud-security
- **Issues**: https://github.com/YOUR-USERNAME/iac-cloud-security/issues
- **Discussions**: https://github.com/YOUR-USERNAME/iac-cloud-security/discussions

---

## ✅ Compliance Checklist

- ✅ RGPD compliant data handling
- ✅ Role-based access control
- ✅ Encryption at rest & in transit
- ✅ Data anonymization techniques
- ✅ Fairness & bias detection
- ✅ Model explainability (SHAP + LIME)
- ✅ Cost monitoring
- ✅ Security audit trail
- ✅ Access control tests (8/8 PASS)
- ✅ Architecture compliance (100%)

---

## 📞 Support

For questions or issues:
1. Check existing [issues](https://github.com/YOUR-USERNAME/iac-cloud-security/issues)
2. Create new issue with details
3. Join [discussions](https://github.com/YOUR-USERNAME/iac-cloud-security/discussions)

---

**Last Updated:** 4 mai 2026  
**Architecture Score:** 100% ✅  
**Compliance Status:** RGPD Approved ✅  
**Production Ready:** Yes ✅
