from sklearn.pipeline import Pipeline

from xgboost import XGBClassifier

import joblib

def build_xgb_model(preprocessor):

    model = Pipeline(

        steps=[

            (
                "preprocessor",
                preprocessor
            ),

            (
                "model",
                XGBClassifier(

                    tree_method="hist",

                    random_state=42,

                    eval_metric="logloss",

                    subsample=0.8,

                    n_estimators=100,

                    max_depth=6,

                    learning_rate=0.01,

                    colsample_bytree=0.8

                )
            )

        ]

    )

    return model


def train_model(
    model,
    X_train,
    y_train
):

    model.fit(
        X_train,
        y_train
    )

    return model


def predict_proba(
    model,
    X
):

    return model.predict_proba(X)[:,1]

def save_model(
    model,
    filepath
):

    joblib.dump(
        model,
        filepath
    )


def load_model(
    filepath
):

    return joblib.load(
        filepath
    )