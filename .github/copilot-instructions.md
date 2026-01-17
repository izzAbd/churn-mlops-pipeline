# AI Agent Instructions for Churn Decision System

## Project Overview
This is an **end-to-end customer churn prediction and decision-making system**, not just a binary classifier. The goal is to help retention teams identify at-risk customers and recommend actionable retention strategies, optimizing for business value (cost-aware decisions) rather than raw accuracy.

## Core Architecture

### Three-Layer Design
1. **Preprocessing Layer** (`src/preprocessing/`): Clean and transform raw telco customer data
2. **Modeling Layer** (`src/modeling/`): Train churn prediction models optimized for high recall on churned customers
3. **Decision Layer** (`src/decision/`): Convert predictions into business-friendly risk levels and retention recommendations

### Feature Engineering (`src/features/`)
Focus on **interpretable features** that non-technical users understand:
- **Demographic**: senior_citizen, partner, dependents status
- **Contract Risk**: contract type (month-to-month shows ~40% churn vs 2-5% for longer terms)
- **Payment Issues**: electronic_check payment (57% of churners use this - potential system problem)
- **Geographic**: city-level churn variance (some cities show 2-3x higher churn)

Avoid black-box feature engineering; prioritize business-explainable features.

### Key Data Insights (from EDA)
- **Imbalanced target**: ~27% churn (handle with appropriate metrics, not just accuracy)
- **Strong risk indicators**: Contract type >> payment method > senior status > partner/dependents
- **Gender has minimal predictive power** - deprioritize
- Data source: `/data/raw/telco.xlsx` (pandas-readable Excel file)

## Critical Workflows

### Development Workflow
```powershell
# Setup
pip install -r requirements.txt

# Run EDA (validates data understanding)
jupyter notebook notebooks/01_eda_business_understanding.ipynb

# Execute pipeline (preprocessing → modeling → decision)
python -m src.preprocessing.main
python -m src.modeling.main
python -m src.decision.main
```

### Success Metrics (Not Accuracy!)
- **Primary**: Recall ≥ 85% on churned customers (minimize missed high-risk customers)
- **Secondary**: Estimated cost savings from retention actions
- **Tertiary**: Business teams can act on output without ML expertise

### Testing Strategy
- `tests/` folder for unit tests
- Test preprocessing pipeline handles edge cases (missing cities, contract types)
- Test decision layer logic produces correct risk levels and recommendations
- Validate model outputs match business thresholds

## Design Patterns & Conventions

### Decision Rules Over Complex Models
The decision layer uses **rule-based recommendations**, not model outputs alone:
- High churn probability (>60%) → "Premium retention offer"
- Medium (30-60%) + month-to-month → "Lock in longer contract"
- Electronic check payer → "Investigate payment issues"

Keep these rules explicit and auditable, NOT in scikit-learn pipelines.

### Reproducibility & Retraining
- Save model artifacts to `models/` with timestamps
- Log all preprocessing transformations (standardization, encoding choices)
- Support batch predictions (`data/processed/` output) AND real-time API calls
- Never hardcode thresholds in code; use config files

### Business-First Naming
- Avoid ML jargon in decision layer outputs
- Use "High/Medium/Low Risk" instead of probabilities where possible
- Recommendation field is the **primary output**, not confidence scores

## Integration Points

### API Layer (`api/`)
Currently empty but planned:
- REST endpoint for single customer prediction + recommendation
- Batch upload for daily/weekly customer reviews
- Integrate with CRM systems (future scope)

### Monitoring (`src/monitoring/`)
Track model performance over time:
- Actual churn vs predicted churn (weekly)
- Recommendation action rates (did retention team act?)
- Feature drift (contract distribution changes?)
- Payment method issues (monitor electronic check problems)

## Common Pitfalls to Avoid

1. **Optimizing for accuracy** instead of recall/business value
2. **Using gender as a feature** (minimal signal, adds complexity)
3. **Hardcoding decision thresholds** in models (make them configurable)  
4. **Ignoring data quality** in preprocessing (validate column names, missing values)
5. **Overcomplicating features** (interpretability > marginal accuracy gains)

## File Structure Reference

```
src/
├── preprocessing/    → Handle missing values, type conversions, standardization
├── features/        → Feature engineering (contract_risk, payment_risk, etc.)
├── modeling/        → Model training with recall-optimization
├── decision/        → Rule-based recommendation engine
└── monitoring/      → Drift detection, performance tracking

data/
├── raw/             → telco.xlsx (source, never modify)
└── processed/       → Outputs from preprocessing stage

notebooks/
└── 01_eda_business_understanding.ipynb  → Start here to understand customer segments
```

## When to Ask for Clarification

- If a feature's business meaning is unclear (ask, don't guess)
- If model performance drops unexpectedly (check data pipeline first)
- If decision rules conflict with business priorities (align with retention team)
- If adding new data sources (validate against existing customer IDs first)
