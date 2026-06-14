from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler
)

from sklearn.impute import SimpleImputer


def create_target(df):

    df = df.copy()

    df["target"] = (
        df["y"]
        .map({
            "no": 0,
            "yes": 1
        })
    )

    return df


def remove_duplicates(df):

    return df.drop_duplicates()


def remove_leakage(df):

    return df.drop(
        columns=["duration"]
    )


def get_feature_lists():

    categorical_features = [

        "job",
        "marital",
        "education",
        "default",
        "housing",
        "loan",
        "contact",
        "month",
        "day_of_week",
        "poutcome"

    ]

    numerical_features = [

        "age",
        "campaign",
        "pdays",
        "previous",
        "emp.var.rate",
        "cons.price.idx",
        "cons.conf.idx",
        "euribor3m",
        "nr.employed"

    ]

    return (
        categorical_features,
        numerical_features
    )


def build_preprocessor():

    (
        categorical_features,
        numerical_features
    ) = get_feature_lists()

    categorical_transformer = Pipeline(

        steps=[

            (
                "imputer",
                SimpleImputer(
                    strategy="most_frequent"
                )
            ),

            (
                "onehot",
                OneHotEncoder(
                    handle_unknown="ignore"
                )
            )

        ]

    )

    numerical_transformer = Pipeline(

        steps=[

            (
                "imputer",
                SimpleImputer(
                    strategy="median"
                )
            ),

            (
                "scaler",
                StandardScaler()
            )

        ]

    )

    preprocessor = ColumnTransformer(

        transformers=[

            (
                "cat",
                categorical_transformer,
                categorical_features
            ),

            (
                "num",
                numerical_transformer,
                numerical_features
            )

        ]

    )

    return preprocessor