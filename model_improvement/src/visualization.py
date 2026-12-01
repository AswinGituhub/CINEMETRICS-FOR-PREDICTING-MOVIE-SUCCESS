import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from pathlib import Path
from typing import Optional
from sklearn.metrics import roc_curve, auc
from model_improvement.src.config import FIGURES_DIR

# Set clean aesthetic style
plt.style.use("seaborn-v0_8-darkgrid" if "seaborn-v0_8-darkgrid" in plt.style.available else "default")
sns.set_theme(style="whitegrid", palette="deep")


def ensure_figures_dir(output_dir: Optional[Path] = None) -> Path:
    target_dir = output_dir or FIGURES_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir


def plot_budget_distribution(df: pd.DataFrame, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["budget"] / 1e6, kde=True, color="#1f77b4", ax=ax, bins=30)
    ax.set_title("Distribution of Movie Production Budgets ($ Millions)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Production Budget ($ Millions)")
    ax.set_ylabel("Movie Count")
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_revenue_distribution(df: pd.DataFrame, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 5))
    if "revenue" in df.columns:
        sns.histplot(df["revenue"] / 1e6, kde=True, color="#2ca02c", ax=ax, bins=30)
        ax.set_title("Distribution of Worldwide Box Office Revenue ($ Millions)", fontsize=14, fontweight="bold")
        ax.set_xlabel("Worldwide Revenue ($ Millions)")
        ax.set_ylabel("Movie Count")
        plt.tight_layout()
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_success_class_distribution(df: pd.DataFrame, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(7, 5))
    counts = df["success"].value_counts().rename({1: "Successful (ROI >= 2.0)", 0: "Not Successful"})
    palette = ["#e74c3c", "#2ecc71"]
    sns.barplot(x=counts.index, y=counts.values, hue=counts.index, palette=palette, legend=False, ax=ax)
    ax.set_title("Historical Target Class Distribution", fontsize=14, fontweight="bold")
    ax.set_ylabel("Number of Movies")
    for p in ax.patches:
        ax.annotate(f"{int(p.get_height())}\n({p.get_height()/len(df):.1%})", 
                    (p.get_x() + p.get_width() / 2., p.get_height() / 2),
                    ha='center', va='center', fontsize=12, color='white', fontweight='bold')
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_success_by_genre(df: pd.DataFrame, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 6))
    genre_success = df.groupby("primary_genre")["success"].agg(["count", "mean"]).reset_index()
    genre_success = genre_success[genre_success["count"] >= 15].sort_values(by="mean", ascending=False)
    
    sns.barplot(x="mean", y="primary_genre", data=genre_success, hue="primary_genre", palette="viridis", legend=False, ax=ax)
    ax.set_title("Success Rate (ROI >= 2.0) by Primary Genre (Min 15 Movies)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Success Rate")
    ax.set_ylabel("Primary Genre")
    ax.set_xlim(0, 1.0)
    for p in ax.patches:
        ax.annotate(f"{p.get_width():.1%}", 
                    (p.get_width() + 0.02, p.get_y() + p.get_height()/2),
                    va='center', fontsize=10)
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_success_by_budget_category(df: pd.DataFrame, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 5))
    order = ["Micro/Indie (<$5M)", "Low ($5M-$20M)", "Mid ($20M-$60M)", "High ($60M-$120M)", "Blockbuster (>$120M)"]
    existing_order = [cat for cat in order if cat in df["budget_category"].unique()]
    
    budget_succ = df.groupby("budget_category")["success"].mean().reindex(existing_order).reset_index()
    sns.barplot(x="budget_category", y="success", data=budget_succ, hue="budget_category", palette="crest", legend=False, ax=ax)
    ax.set_title("Historical Success Rate by Budget Tier", fontsize=14, fontweight="bold")
    ax.set_xlabel("Budget Category")
    ax.set_ylabel("Success Rate")
    ax.set_ylim(0, 1.0)
    plt.xticks(rotation=15)
    for p in ax.patches:
        ax.annotate(f"{p.get_height():.1%}", 
                    (p.get_x() + p.get_width()/2., p.get_height() + 0.02),
                    ha='center', fontsize=10, fontweight='bold')
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_release_season_trends(df: pd.DataFrame, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(8, 5))
    season_order = ["Winter", "Spring", "Summer", "Fall"]
    season_succ = df.groupby("release_season")["success"].mean().reindex(season_order).reset_index()
    sns.barplot(x="release_season", y="success", data=season_succ, hue="release_season", palette="flare", legend=False, ax=ax)
    ax.set_title("Historical Success Rate by Release Season", fontsize=14, fontweight="bold")
    ax.set_xlabel("Release Season")
    ax.set_ylabel("Success Rate")
    ax.set_ylim(0, 1.0)
    for p in ax.patches:
        ax.annotate(f"{p.get_height():.1%}", 
                    (p.get_x() + p.get_width()/2., p.get_height() + 0.02),
                    ha='center', fontsize=10, fontweight='bold')
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_confusion_matrix(cm_dict: dict, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(6, 5))
    cm_array = np.array([
        [cm_dict["tn"], cm_dict["fp"]],
        [cm_dict["fn"], cm_dict["tp"]]
    ])
    sns.heatmap(cm_array, annot=True, fmt="d", cmap="Blues", cbar=False, ax=ax,
                xticklabels=["Not Successful", "Successful"],
                yticklabels=["Not Successful", "Successful"])
    ax.set_title("Confusion Matrix (Test Set Evaluation)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Predicted Success Status", fontweight="bold")
    ax.set_ylabel("True Success Status", fontweight="bold")
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_feature_importance_bar(importance_df: pd.DataFrame, top_n: int = 15, save_path: Optional[Path] = None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(10, 6))
    data = importance_df.head(top_n)
    sns.barplot(x="importance", y="clean_feature", data=data, hue="clean_feature", palette="rocket", legend=False, ax=ax)
    ax.set_title(f"Top {top_n} Most Predictive Movie Features", fontsize=14, fontweight="bold")
    ax.set_xlabel("Feature Importance Score (Predictive Weight)")
    ax.set_ylabel("Pre-Release Feature")
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig


def plot_roc_curve(y_true, y_prob, save_path: Optional[Path] = None) -> plt.Figure:
    fpr, tpr, _ = roc_curve(y_true, y_prob)
    roc_auc = auc(fpr, tpr)
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot(fpr, tpr, color="#2ecc71", lw=2, label=f"ROC curve (AUC = {roc_auc:.4f})")
    ax.plot([0, 1], [0, 1], color="#95a5a6", lw=1.5, linestyle="--")
    ax.set_xlim([0.0, 1.0])
    ax.set_ylim([0.0, 1.05])
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("Receiver Operating Characteristic (ROC) Curve", fontsize=13, fontweight="bold")
    ax.legend(loc="lower right")
    plt.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=300, bbox_inches="tight")
    return fig
