# 📦 ML Pipeline Demo (Evolution 3)

End-to-end machine learning pipeline, includes:

- Data ingestion  
- Validation  
- Transformation  
- Model training  
- Model evaluation  
- Configuration-driven execution  
- Isolated scripts for each step  
- Artifact and model output management  

May be integrated va Airflow and potentially Dagster

---

## 🧱 Project Structure
ml-pipeline-evolution/
│
├── configs/                     
│   ├── base.yaml
│   ├── data_ingestion.yaml
│   ├── training.yaml
│   └── evaluation.yaml
│
├── data/                        
│
├── src/
│   ├── ingestion/
│   ├── validation/
│   ├── transform/
│   ├── train/
│   └── evaluate/
│
├── scripts/
│   ├── run_ingestion.py
│   ├── run_validation.py
│   ├── run_transform.py
│   ├── run_training.py
│   └── run_evaluation.py
│
├── models/
│
├── artifacts/
│
├── notebooks/
│
└── README.md



---

## ▶️ How to Run

### **1. Clone**
```bash
git clone https://github.com/ProperAI/ml-pipeline-evolution
cd ml-pipeline-evolution


python scripts/run_ingestion.py --config configs/data_ingestion.yaml
python scripts/run_validation.py --config configs/base.yaml
python scripts/run_transform.py --config configs/base.yaml
python scripts/run_training.py --config configs/training.yaml
python scripts/run_evaluation.py --config configs/evaluation.yaml

Outputs are saved to:

/data
/artifacts
/models

Features
Modular, testable pipeline components
Configuration-driven execution
Logging and metrics
Defined input/output boundaries per stage
Reproducible and environment-agnostic execution
Extendible via orchestration/workflow tools

Tech Stack
Python 3.10+
Pandas
Scikit-learn
PyYAML
Standard logging


