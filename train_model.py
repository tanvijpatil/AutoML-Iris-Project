from pycaret.datasets import get_data
from pycaret.classification import *

# Load iris dataset
data = get_data('iris')

# Setup AutoML environment
clf = setup(
    data,
    target='species',
    session_id=123
)

# Compare different ML models automatically
best_model = compare_models()

# Save best model
save_model(best_model, 'iris_model')

print("Best model trained successfully!")