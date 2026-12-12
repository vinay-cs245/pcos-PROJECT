import os
import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import tensorflow as tf

from PIL import Image
from ui_theme import apply_theme


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="PCOS Assessment",
    page_icon="🩺",
    layout="wide"
)

apply_theme()


# ============================================================
# LOAD MODELS
# ============================================================

@st.cache_resource
def load_models():

    clinical_model = joblib.load(
        "models/pcos_clinical_hormone_xgboost.pkl"
    )

    full_model = joblib.load(
        "models/pcos_clinical_hormone_ultrasound_xgboost.pkl"
    )

    image_model = tf.keras.models.load_model(
        "models/efficientnet_final.keras"
    )

    return clinical_model, full_model, image_model


clinical_model, full_model, image_model = load_models()


# ============================================================
# LOAD IMAGE MODEL CONFIGURATION
# ============================================================

@st.cache_data
def load_image_config():

    config_path = "models/image_model_config.json"

    if not os.path.exists(config_path):
        st.error("image_model_config.json not found.")
        st.stop()

    with open(config_path, "r") as f:
        return json.load(f)


image_config = load_image_config()


# ============================================================

# THRESHOLDS
# ============================================================

clinical_threshold = 0.21
full_threshold = 0.34

image_threshold = image_config["pcos_threshold"]
image_weight = 0.60
structured_weight = 0.40
combined_threshold = 0.50


# ============================================================
# EFFICIENTNET IMAGE PREDICTION
# ============================================================

def predict_ultrasound(image):

    # Convert image to RGB
    image = image.convert("RGB")

    # Use exact image size from configuration
    image_size = tuple(
        image_config["image_size"]
    )

    # Resize to 224 x 224
    image = image.resize(image_size)

    # Convert to NumPy array
    image_array = np.asarray(
        image
    ).astype("float32")

    # Add batch dimension
    image_array = np.expand_dims(
        image_array,
        axis=0
    )

    # EfficientNet prediction
    model_output = image_model.predict(
        image_array,
        verbose=0
    )[0][0]

    # Your configuration states:
    # PCOS probability = 1 - model output
    pcos_probability = 1 - model_output

    return float(pcos_probability)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <section class="pcos-hero">
        <p class="hero-kicker">Personalized assessment</p>
        <h1>PCOS risk assessment</h1>
        <p class="hero-copy">
            Share the clinical, hormonal, and ultrasound information you have.
            The system will use the matching model pathway.
        </p>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="soft-note">
        For research and educational use only. This assessment is not a
        medical diagnosis and does not replace professional healthcare.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# ULTRASOUND AVAILABILITY
# ============================================================

st.divider()

st.markdown('<p class="section-eyebrow">Step 1 · Available information</p>', unsafe_allow_html=True)
st.header("Do you have ultrasound results?")

ultrasound_available = st.radio(
    "Do you have ultrasound results?",
    ["No", "Yes"],
    horizontal=True
)


# ============================================================
# CLINICAL + HORMONE INFORMATION
# ============================================================

st.divider()

st.markdown('<p class="section-eyebrow">Step 2 · Your details</p>', unsafe_allow_html=True)
st.header("Clinical & hormonal information")

col1, col2 = st.columns(2)


with col1:

    cycle = st.selectbox(
        "Cycle (R/I)",
        ["Regular", "Irregular"]
    )

    cycle_length = st.number_input(
        "Cycle length (days)",
        min_value=1.0,
        max_value=100.0,
        value=28.0
    )

    hair_growth = st.selectbox(
        "Hair growth (Y/N)",
        ["No", "Yes"]
    )

    pimples = st.selectbox(
        "Pimples (Y/N)",
        ["No", "Yes"]
    )

    hair_loss = st.selectbox(
        "Hair loss (Y/N)",
        ["No", "Yes"]
    )

    skin_darkening = st.selectbox(
        "Skin darkening (Y/N)",
        ["No", "Yes"]
    )

    weight_gain = st.selectbox(
        "Weight gain (Y/N)",
        ["No", "Yes"]
    )


with col2:

    age = st.number_input(
        "Age (years)",
        min_value=1.0,
        max_value=100.0,
        value=25.0
    )

    amh = st.number_input(
        "AMH (ng/mL)",
        min_value=0.0,
        value=1.0
    )

    lh = st.number_input(
        "LH (mIU/mL)",
        min_value=0.0,
        value=1.0
    )

    fsh = st.number_input(
        "FSH (mIU/mL)",
        min_value=0.0,
        value=1.0
    )

    tsh = st.number_input(
        "TSH (mIU/L)",
        min_value=0.0,
        value=1.0
    )

    prl = st.number_input(
        "PRL (ng/mL)",
        min_value=0.0,
        value=1.0
    )


# ============================================================
# ULTRASOUND OPTIONS
# ============================================================

ultrasound_type = None
ultrasound_image = None
path_b_measurements_only = "Ultrasound measurements + your health details"
image_only = "Ultrasound image only"
path_a_with_image = "Ultrasound image + your health and hormone details"
path_b_with_image = "Ultrasound image + measurements + your health details"


if ultrasound_available == "Yes":

    st.divider()

    st.markdown('<p class="section-eyebrow">Step 3 · Ultrasound</p>', unsafe_allow_html=True)
    st.header("Add ultrasound information")

    ultrasound_type = st.radio(
        "What ultrasound information do you have?",
        [
            path_b_measurements_only,
            image_only,
            path_a_with_image,
            path_b_with_image
        ],
        horizontal=False
    )
    st.caption(
        "Your health and hormone details are collected above. "
        "Choose the ultrasound information you want included."
    )

    if ultrasound_type in (image_only, path_a_with_image, path_b_with_image):
        ultrasound_image = st.file_uploader(
            "Upload ultrasound image",
            type=["jpg", "jpeg", "png"]
        )


# ============================================================
# ULTRASOUND MEASUREMENTS
# ============================================================

if (
    ultrasound_available == "Yes"
    and ultrasound_type in (path_b_measurements_only, path_b_with_image)
):

    st.subheader("Ultrasound measurements")

    us_col1, us_col2 = st.columns(2)


    with us_col1:

        follicle_left = st.number_input(
            "Follicle No. (L)",
            min_value=0.0,
            value=0.0
        )

        follicle_right = st.number_input(
            "Follicle No. (R)",
            min_value=0.0,
            value=0.0
        )

        follicle_size_left = st.number_input(
            "Avg. F size (L) (mm)",
            min_value=0.0,
            value=0.0
        )


    with us_col2:

        follicle_size_right = st.number_input(
            "Avg. F size (R) (mm)",
            min_value=0.0,
            value=0.0
        )

        endometrium = st.number_input(
            "Endometrium (mm)",
            min_value=0.0,
            value=0.0
        )


# ============================================================
# PREDICTION BUTTON
# ============================================================

st.divider()

predict_button = st.button(
    "Predict PCOS",
    type="primary",
    use_container_width=True
)


if predict_button:

    # ========================================================
    # VALIDATE ULTRASOUND IMAGE
    # ========================================================

    if (
        ultrasound_available == "Yes"
        and ultrasound_type in (image_only, path_a_with_image, path_b_with_image)
    ):

        if ultrasound_image is None:

            st.error(
                "Please upload an ultrasound image."
            )

            st.stop()


    # ========================================================
    # CONVERT CATEGORICAL VALUES
    # ========================================================

    cycle_value = (
        1 if cycle == "Irregular" else 0
    )

    hair_growth_value = (
        1 if hair_growth == "Yes" else 0
    )

    pimples_value = (
        1 if pimples == "Yes" else 0
    )

    hair_loss_value = (
        1 if hair_loss == "Yes" else 0
    )

    skin_darkening_value = (
        1 if skin_darkening == "Yes" else 0
    )

    weight_gain_value = (
        1 if weight_gain == "Yes" else 0
    )


    # ========================================================
    # CLINICAL + HORMONE INPUT
    # ========================================================

    input_data = {

        "Age (yrs)": age,

        "Cycle(R/I)": cycle_value,

        "Cycle length(days)": cycle_length,

        "hair growth(Y/N)": hair_growth_value,

        "Pimples(Y/N)": pimples_value,

        "Hair loss(Y/N)": hair_loss_value,

        "Skin darkening (Y/N)": skin_darkening_value,

        "Weight gain(Y/N)": weight_gain_value,

        "AMH(ng/mL)": amh,

        "LH(mIU/mL)": lh,

        "FSH(mIU/mL)": fsh,

        "TSH (mIU/L)": tsh,

        "PRL(ng/mL)": prl
    }


    # ========================================================
    # PATH 1 — NO ULTRASOUND
    # ========================================================

    if ultrasound_available == "No":

        clinical_input = pd.DataFrame(
            [input_data]
        )

        probability = clinical_model.predict_proba(
            clinical_input
        )[0, 1]

        prediction = (
            "PCOS"
            if probability >= clinical_threshold
            else "Non-PCOS"
        )


        st.divider()

        st.markdown('<p class="section-eyebrow">Assessment complete</p>', unsafe_allow_html=True)
        st.header("Your result")


        if prediction == "PCOS":

            st.error(
                "Prediction: PCOS"
            )

        else:

            st.success(
                "Prediction: Non-PCOS"
            )


    # ========================================================
    # PATH 2 — ULTRASOUND IMAGE ONLY
    # ========================================================

    elif ultrasound_type == image_only:

        st.divider()

        st.markdown('<p class="section-eyebrow">Image assessment</p>', unsafe_allow_html=True)
        st.header("Ultrasound image result")


        image = Image.open(
            ultrasound_image
        )


        # EfficientNet prediction
        image_probability = predict_ultrasound(
            image
        )


        image_prediction = (
            "PCOS"
            if image_probability >= image_threshold
            else "Non-PCOS"
        )


        col1, col2 = st.columns(2)


        with col1:

            st.image(
                image,
                caption="Uploaded Ultrasound",
                use_container_width=True
            )


        with col2:

            st.metric(
                "PCOS Probability",
                f"{image_probability * 100:.1f}%"
            )


            if image_prediction == "PCOS":

                st.error(
                    "Prediction: PCOS"
                )

            else:

                st.success(
                    "Prediction: Non-PCOS"
                )


    # ========================================================
    # PATH B, WITH OR WITHOUT AN IMAGE
    # ========================================================

    else:

        has_measurements = ultrasound_type in (
            path_b_measurements_only,
            path_b_with_image
        )
        has_image = ultrasound_type in (path_a_with_image, path_b_with_image)

        if has_measurements:
            input_data.update({

                "Follicle No. (L)": follicle_left,

                "Follicle No. (R)": follicle_right,

                "Avg. F size (L) (mm)": follicle_size_left,

                "Avg. F size (R) (mm)": follicle_size_right,

                "Endometrium (mm)": endometrium
            })


        structured_input = pd.DataFrame(
            [input_data]
        )
        structured_model = full_model if has_measurements else clinical_model
        structured_threshold = full_threshold if has_measurements else clinical_threshold
        structured_probability = (
            structured_model.predict_proba(
                structured_input
            )[0, 1]
        )

        if has_image:
            image = Image.open(ultrasound_image)
            image_probability = predict_ultrasound(image)
            combined_probability = (
                image_weight * image_probability
                + structured_weight * structured_probability
            )
            prediction = (
                "PCOS"
                if combined_probability >= combined_threshold
                else "Non-PCOS"
            )
            probability_to_display = combined_probability
        else:
            prediction = (
                "PCOS"
                if structured_probability >= structured_threshold
                else "Non-PCOS"
            )
            probability_to_display = structured_probability


        st.divider()
        st.markdown('<p class="section-eyebrow">Assessment complete</p>', unsafe_allow_html=True)
        st.header("Your result")

        st.metric(
            "PCOS Probability",
            f"{probability_to_display * 100:.1f}%"
        )

        if prediction == "PCOS":
            st.error("Prediction: PCOS")
        else:
            st.success("Prediction: Non-PCOS")

        if has_image:
            st.image(
                image,
                caption="Analyzed Ultrasound Image",
                width=500
            )

# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "PCOS Prediction System • Research/Educational Use"
)