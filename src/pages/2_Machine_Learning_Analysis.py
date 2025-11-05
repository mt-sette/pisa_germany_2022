import streamlit as st
import pandas as pd
from joblib import load

st.set_page_config(
    page_title="Machine Learning Analysis",
    page_icon="🤖",
)

st.header("Score Prediction")

st.markdown(
    """
    Upload a CSV with the same feature columns used to train the model.
    """
)

uploaded_file = st.file_uploader("Upload CSV file with features", type=["csv"])
if uploaded_file is None:
    st.info("Please upload a CSV file to make predictions.")
else:
    try:
        df = pd.read_csv(uploaded_file)
    except Exception as e:
        st.error(f"Failed to read CSV: {e}")
        df = None

    if df is not None:
        st.subheader("Preview of uploaded data")
        st.dataframe(df.head(), use_container_width=True)

        # attempt to load model and feature list from a few likely locations

        model_path = "./src/models/hgbr_pipeline.joblib"
        feat_path = "./src/models/feature_names.joblib"

        model = None
        features = None
        model_err = None
        feat_err = None

        # Load the model and features
        try:
            model = load(model_path)
        except Exception as e:
            model_err = str(e)
            model = None

        try:
            features = load(feat_path)
        except Exception as e:
            feat_err = str(e)
            features = None

        if model is None:
            st.error(
                "Model file hgbr_pipeline.joblib not found in expected locations. "
            )
        elif features is None:
            st.error(
                "Feature list file feature_names.joblib not found in expected locations. "
            )
        else:
            # ensure features is a list-like
            try:
                feature_list = list(features)
            except Exception:
                st.error("Loaded feature_names.joblib is not a list of feature names.")
                feature_list = None

            if feature_list:
                missing = [f for f in feature_list if f not in df.columns]
                if missing:
                    st.error(
                        "Uploaded CSV is missing required features. Missing columns: "
                        + ", ".join(missing)
                    )
                else:
                    X = df[feature_list].copy()
                    # minimal preprocessing for NA values
                    X = X.fillna(0)

                    # Display pre-computed model performance (from training/eval)
                    col_a, col_b, col_c, col_d = st.columns(4)
                    with col_a:
                        st.metric("HGBR R²", "0.729")
                    with col_b:
                        st.metric("HGBR MAE", "36.428")
                    with col_c:
                        st.metric("HGBR RMSE", "45.539")
                    with col_d:
                        st.metric("HGBR MAPE", "7.924%")
                    st.caption(
                        "Model metrics shown are from the HistGradientBoostingRegressor evaluation on holdout / test set."
                    )

                    try:
                        preds = model.predict(X)
                    except Exception as e:
                        st.error(f"Model prediction failed: {e}")
                        preds = None

                    if preds is not None:
                        df_out = df.copy()
                        df_out["predicted_score"] = preds

                        st.subheader("Predictions")
                        st.dataframe(
                            df_out[feature_list + ["predicted_score"]].head(),
                            use_container_width=True,
                        )

                        # choose row to inspect
                        idx = st.number_input(
                            "Select row index to inspect prediction",
                            min_value=0,
                            max_value=max(0, len(df_out) - 1),
                            value=0,
                            step=1,
                        )

                        pred_value = float(df_out.loc[idx, "predicted_score"])
                        st.metric("Predicted Score", f"{pred_value:.2f}")

                        # Simple recommendation based on score ranges (adjust as needed)
                        if pred_value < 350:
                            rec = "Low score — consider targeted interventions (SES support, language programs, tutoring)."
                        elif pred_value < 450:
                            rec = "Below average — targeted support recommended (language support, mentoring)."
                        else:
                            rec = "Average or above — maintain current support; monitor progress."

                        st.markdown(f"**Recommendation:** {rec}")

                        try:
                            csv = df_out.to_csv(index=False).encode("utf-8")
                            st.download_button(
                                label="Download predictions as CSV",
                                data=csv,
                                file_name="predictions.csv",
                                mime="text/csv",
                            )
                        except Exception:
                            pass
