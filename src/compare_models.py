import os
import warnings
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    log_loss
)
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
import xgboost as xgb
import mlflow
import mlflow.sklearn
import mlflow.xgboost

warnings.filterwarnings("ignore")

# Prepare data
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Set MLflow experiment
mlflow.set_experiment("model_comparison")

# Define models
models = {
    "decision_tree": DecisionTreeClassifier(max_depth=4),
    "random_forest": RandomForestClassifier(n_estimators=100),
    "gradient_boosting": GradientBoostingClassifier(n_estimators=50),
    "xgboost": xgb.XGBClassifier(use_label_encoder=False, eval_metric="mlogloss", n_estimators=50)
}

# --- Helper Functions ---

def log_confusion_matrix(y_true, y_pred):
    cm = confusion_matrix(y_true, y_pred)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    disp.plot(cmap=plt.cm.Blues)

    path = "confusion_matrix.png"
    plt.savefig(path)
    plt.close()
    mlflow.log_artifact(path)
    os.remove(path)

def log_classification_metrics(y_true, y_pred):
    mlflow.log_metric("accuracy", accuracy_score(y_true, y_pred))
    mlflow.log_metric("precision", precision_score(y_true, y_pred, average="weighted"))
    mlflow.log_metric("recall", recall_score(y_true, y_pred, average="weighted"))
    mlflow.log_metric("f1_score", f1_score(y_true, y_pred, average="weighted"))

def log_loss_curve(name, model, y_true, y_pred_proba=None, eval_result=None):
    if name == "xgboost" and eval_result:
        for i, loss in enumerate(eval_result["validation_0"]["mlogloss"]):
            mlflow.log_metric("mlogloss", loss, step=i)
    elif name == "gradient_boosting" and y_pred_proba is not None:
        for i, proba in enumerate(y_pred_proba):
            loss = log_loss(y_true, proba)
            mlflow.log_metric("log_loss", loss, step=i)

# --- Main Loop ---

for name, model in models.items():
    with mlflow.start_run(run_name=name):
        input_example = X_test[:1]

        if name == "xgboost":
            eval_result = {}
            model.fit(
                X_train, y_train,
                eval_set=[(X_test, y_test)],
                # evals_result=eval_result,
                verbose=False
            )
            eval_result = model.evals_result()
            mlflow.xgboost.log_model(model, "model", input_example=input_example)
            log_loss_curve(name, model, y_test, eval_result=eval_result)

        elif name == "gradient_boosting":
            model.fit(X_train, y_train)
            staged_pred_proba = list(model.staged_predict_proba(X_test))
            mlflow.sklearn.log_model(model, "model", input_example=input_example)
            log_loss_curve(name, model, y_test, y_pred_proba=staged_pred_proba)

        else:
            model.fit(X_train, y_train)
            mlflow.sklearn.log_model(model, "model", input_example=input_example)

        y_pred = model.predict(X_test)
        log_classification_metrics(y_test, y_pred)
        log_confusion_matrix(y_test, y_pred)

        mlflow.log_param("model_type", name)
        print(f"{name}: accuracy={accuracy_score(y_test, y_pred):.3f}")
