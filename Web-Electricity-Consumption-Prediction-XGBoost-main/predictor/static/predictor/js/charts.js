/* ==========================================================
   ELECTRICITY CONSUMPTION PREDICTION
   CHARTS.JS
========================================================== */


/* ==========================================================
   CHECK FOR CHART DATA
========================================================== */

if (
    typeof actualPredictedData !== "undefined" &&
    actualPredictedData.length > 0
) {

    /* ======================================================
       ACTUAL VS PREDICTED
    ====================================================== */

    const actualValues =
        actualPredictedData.map(
            item => Number(item.Actual)
        );


    const predictedValues =
        actualPredictedData.map(
            item => Number(item.Predicted)
        );


    /*
       Display the first 100 test records,
       matching the original Python project.
    */

    const chartLimit =
        Math.min(
            100,
            actualValues.length
        );


    const recordLabels =
        Array.from(
            {
                length: chartLimit
            },
            (_, index) => index + 1
        );


    const actualPredictedCanvas =
        document.getElementById(
            "actualPredictedChart"
        );


    if (actualPredictedCanvas) {

        new Chart(
            actualPredictedCanvas,
            {

                type: "line",

                data: {

                    labels:
                        recordLabels,

                    datasets: [

                        {

                            label:
                                "Actual Consumption",

                            data:
                                actualValues.slice(
                                    0,
                                    chartLimit
                                ),

                            borderWidth: 2,

                            pointRadius: 0,

                            pointHoverRadius: 4,

                            tension: 0.25

                        },

                        {

                            label:
                                "Predicted Consumption",

                            data:
                                predictedValues.slice(
                                    0,
                                    chartLimit
                                ),

                            borderWidth: 2,

                            pointRadius: 0,

                            pointHoverRadius: 4,

                            tension: 0.25

                        }

                    ]

                },

                options: {

                    responsive: true,

                    maintainAspectRatio: false,

                    interaction: {

                        mode: "index",

                        intersect: false

                    },

                    plugins: {

                        legend: {

                            position: "top"

                        },

                        tooltip: {

                            mode: "index",

                            intersect: false

                        }

                    },

                    scales: {

                        x: {

                            title: {

                                display: true,

                                text:
                                    "Test Records"

                            }

                        },

                        y: {

                            title: {

                                display: true,

                                text:
                                    "Electricity Consumed (kWh)"

                            }

                        }

                    }

                }

            }
        );

    }

}


/* ==========================================================
   FEATURE IMPORTANCE
========================================================== */

if (
    typeof featureImportanceData !== "undefined" &&
    featureImportanceData.length > 0
) {


    const featureLabels =
        featureImportanceData.map(
            item => item.Feature
        );


    const importanceValues =
        featureImportanceData.map(
            item => Number(item.Importance)
        );


    const featureImportanceCanvas =
        document.getElementById(
            "featureImportanceChart"
        );


    if (featureImportanceCanvas) {

        new Chart(
            featureImportanceCanvas,
            {

                type: "bar",

                data: {

                    labels:
                        featureLabels,

                    datasets: [

                        {

                            label:
                                "Feature Importance",

                            data:
                                importanceValues,

                            borderWidth: 1

                        }

                    ]

                },

                options: {

                    indexAxis: "y",

                    responsive: true,

                    maintainAspectRatio: false,

                    plugins: {

                        legend: {

                            display: false

                        },

                        tooltip: {

                            callbacks: {

                                label:
                                    function(context) {

                                        return (
                                            " Importance: " +
                                            Number(
                                                context.raw
                                            ).toFixed(6)
                                        );

                                    }

                            }

                        }

                    },

                    scales: {

                        x: {

                            beginAtZero: true,

                            title: {

                                display: true,

                                text:
                                    "Importance"

                            }

                        },

                        y: {

                            title: {

                                display: true,

                                text:
                                    "Features"

                            }

                        }

                    }

                }

            }
        );

    }

}