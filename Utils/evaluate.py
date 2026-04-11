import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    classification_report, confusion_matrix,
    roc_auc_score, roc_curve, f1_score,
    precision_recall_curve, accuracy_score, average_precision_score
)

def evaluate_model(model, X_test, y_test, model_name="Model"):
    """
    Evaluates a classification model and displays:
    - Accuracy, F1 Score, ROC-AUC
    - Confusion Matrix
    - ROC Curve
    - Precision-Recall Curve
    - Classification Report

    Parameters:
        model      : trained sklearn model
        X_test     : test features
        y_test     : true labels
        model_name : name to display in plots (string)
    """

    y_pred  = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]

    # ── Scores ──────────────────────────────────────────
    acc = accuracy_score(y_test, y_pred)
    f1  = f1_score(y_test, y_pred)
    auc = roc_auc_score(y_test, y_proba)

    print("=" * 45)
    print(f"  📊 Evaluation Report — {model_name}")
    print("=" * 45)
    print(f"  Accuracy  : {acc:.4f}")
    print(f"  F1 Score  : {f1:.4f}")
    print(f"  ROC-AUC   : {auc:.4f}")
    print("=" * 45)
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred,
          target_names=['Not Converted', 'Converted']))

    # ── Plots ────────────────────────────────────────────
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle(f'Evaluation — {model_name}', fontsize=15, fontweight='bold')

    # 1. Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[0],
                xticklabels=['Not Converted', 'Converted'],
                yticklabels=['Not Converted', 'Converted'])
    axes[0].set_title('Confusion Matrix')
    axes[0].set_ylabel('Actual')
    axes[0].set_xlabel('Predicted')

    # 2. ROC Curve
    fpr, tpr, _ = roc_curve(y_test, y_proba)
    axes[1].plot(fpr, tpr, color='steelblue', lw=2,
                 label=f'AUC = {auc:.3f}')
    axes[1].plot([0,1], [0,1], 'k--', lw=1)
    axes[1].set_title('ROC Curve')
    axes[1].set_xlabel('False Positive Rate')
    axes[1].set_ylabel('True Positive Rate')
    axes[1].legend(loc='lower right')

    # 3. Precision-Recall Curve
    precision, recall, _ = precision_recall_curve(y_test, y_proba)
    ap = average_precision_score(y_test, y_proba)
    axes[2].plot(recall, precision, color='darkorange', lw=2,
                 label=f'AP = {ap:.3f}')
    axes[2].set_title('Precision-Recall Curve')
    axes[2].set_xlabel('Recall')
    axes[2].set_ylabel('Precision')
    axes[2].legend(loc='upper right')

    plt.tight_layout()
    plt.show()

    # ── Return scores dict ───────────────────────────────
    return {
        'Model'    : model_name,
        'Accuracy' : round(acc, 4),
        'F1 Score' : round(f1, 4),
        'ROC-AUC'  : round(auc, 4)
    }