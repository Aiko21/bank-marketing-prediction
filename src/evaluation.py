from sklearn.metrics import (

    roc_auc_score,

    precision_score,

    recall_score,

    f1_score

)


def evaluate_model(
    y_true,
    pred_prob
):

    return roc_auc_score(
        y_true,
        pred_prob
    )


def threshold_metrics(
    y_true,
    pred_prob,
    threshold=0.20
):

    pred = (
        pred_prob >= threshold
    ).astype(int)

    return {

        "precision":
            precision_score(
                y_true,
                pred
            ),

        "recall":
            recall_score(
                y_true,
                pred
            ),

        "f1":
            f1_score(
                y_true,
                pred
            )

    }


def business_metrics(
    y_true,
    pred_prob,
    threshold=0.20
):

    pred = (
        pred_prob >= threshold
    ).astype(int)

    targeted_customers = pred.sum()

    subscribers_found = (

        (pred == 1)

        &

        (y_true == 1)

    ).sum()

    total_subscribers = (
        y_true == 1
    ).sum()

    coverage = (

        subscribers_found

        /

        total_subscribers

    )

    return {

        "targeted_customers":
            targeted_customers,

        "subscribers_found":
            subscribers_found,

        "coverage":
            coverage

    }