import pandas as pd
import numpy as np

def calculate_psi(
    expected,
    actual,
    buckets=10
):

    expected_perc = np.histogram(
        expected,
        buckets
    )[0]

    actual_perc = np.histogram(
        actual,
        buckets
    )[0]

    expected_perc = (
        expected_perc /
        expected_perc.sum()
    )

    actual_perc = (
        actual_perc /
        actual_perc.sum()
    )

    psi = np.sum(
        (
            actual_perc-expected_perc
        ) *
        np.log(
            actual_perc /
            expected_perc
        )
    )

    return psi

print(
    "PSI Monitoring Ready"
)