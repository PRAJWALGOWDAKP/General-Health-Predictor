import streamlit as st
import requests
import os
# FastAPI endpoint

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/predict")

st.set_page_config(
    page_title="Health Prediction",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Health Prediction System")
st.write(
    "Enter the patient's personal details, medical history, "
    "and lifestyle information to get a prediction."
)

# ---------------- PERSONAL DETAILS ----------------

st.header("👤 Personal Details")

col1, col2, col3 = st.columns(3)

with col1:
    sex = st.selectbox(
        "Sex",
        ["Female", "Male"],
        index=None,
        placeholder="Select sex"
    )

with col2:
    age_category = st.selectbox(
        "Age Category",
        [
            "18-24", "25-29", "30-34", "35-39",
            "40-44", "45-49", "50-54", "55-59",
            "60-64", "65-69", "70-74", "75-79", "80+"
        ],
        index=None,
        placeholder="Select age category"
    )

with col3:
    checkup = st.selectbox(
        "Last Medical Checkup",
        [
            "Within the past year",
            "Within the past 2 years",
            "Within the past 5 years",
            "5 or more years ago",
            "Never"
        ],
        index=None,
        placeholder="Select timeframe"
    )

col1, col2 = st.columns(2)

with col1:
    height = st.number_input(
        "Height (cm)",
        min_value=1.0,
        max_value=250.0,
        value=None,
        placeholder="e.g. 170",
        step=1.0
    )

with col2:
    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        max_value=500.0,
        value=None,
        placeholder="e.g. 70",
        step=1.0
    )

# Calculate BMI automatically if values are provided
if height and weight:
    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)
    st.metric("Calculated BMI", bmi)
else:
    bmi = None
    st.info("Enter height and weight to calculate BMI.")

# ---------------- MEDICAL HISTORY ----------------

st.header("🏥 Medical History")

col1, col2, col3 = st.columns(3)

with col1:
    heart_disease = st.selectbox(
        "Heart Disease", ["No", "Yes"], index=None, placeholder="Select option"
    )
    skin_cancer = st.selectbox(
        "Skin Cancer", ["No", "Yes"], index=None, placeholder="Select option"
    )
    other_cancer = st.selectbox(
        "Other Cancer", ["No", "Yes"], index=None, placeholder="Select option"
    )

with col2:
    depression = st.selectbox(
        "Depression", ["No", "Yes"], index=None, placeholder="Select option"
    )
    arthritis = st.selectbox(
        "Arthritis", ["No", "Yes"], index=None, placeholder="Select option"
    )
    diabetes = st.selectbox(
        "Diabetes",
        [
            "No",
            "Yes",
            "No, pre-diabetes or borderline diabetes",
            "Yes, but female told only during pregnancy"
        ],
        index=None,
        placeholder="Select diabetes status"
    )

with col3:
    exercise = st.selectbox(
        "Do you exercise?", ["Yes", "No"], index=None, placeholder="Select option"
    )
    smoking = st.selectbox(
        "Smoking History", ["No", "Yes"], index=None, placeholder="Select option"
    )

# ---------------- LIFESTYLE ----------------

st.header("🥗 Lifestyle Information")

col1, col2 = st.columns(2)

with col1:
    alcohol = st.number_input(
        "Alcohol Consumption (drinks per month)",
        min_value=0.0,
        value=None,
        placeholder="e.g. 0",
        step=1.0
    )

    fruit = st.number_input(
        "Fruit Consumption (servings per month)",
        min_value=0.0,
        value=None,
        placeholder="e.g. 30",
        step=1.0
    )

with col2:
    vegetables = st.number_input(
        "Green Vegetable Consumption (servings per month)",
        min_value=0.0,
        value=None,
        placeholder="e.g. 30",
        step=1.0
    )

    fried_potato = st.number_input(
        "Fried Potato Consumption (servings per month)",
        min_value=0.0,
        value=None,
        placeholder="e.g. 5",
        step=1.0
    )

# ---------------- CALCULATED INFORMATION ----------------

st.header("📊 Calculated Information")

if skin_cancer and other_cancer:
    cancer = (
        "Yes"
        if skin_cancer == "Yes" or other_cancer == "Yes"
        else "No"
    )
else:
    cancer = "Pending selection"

col1, col2 = st.columns(2)

with col1:
    st.metric("BMI", bmi if bmi is not None else "N/A")

with col2:
    st.metric("Cancer Status", cancer)

# ---------------- PREDICTION ----------------

st.divider()

if st.button("Predict Health Status", type="primary", use_container_width=True):

    # Keys match the FastAPI Pydantic model aliases
    user_data = {
        "Checkup": checkup,
        "Exercise": exercise,
        "Heart_Disease": heart_disease,
        "Skin_Cancer": skin_cancer,
        "Other_Cancer": other_cancer,
        "Depression": depression,
        "Diabetes": diabetes,
        "Arthritis": arthritis,
        "Sex": sex,
        "Age_Category": age_category,
        "Height_(cm)": height,
        "Weight_(kg)": weight,
        "Smoking_History": smoking,
        "Alcohol_Consumption": alcohol,
        "Fruit_Consumption": fruit,
        "Green_Vegetables_Consumption": vegetables,
        "FriedPotato_Consumption": fried_potato
    }
    if None in user_data.values():
      st.error("Please fill in all fields before predicting.")
      st.stop()

    try:
        with st.spinner("Predicting health status..."):
            response = requests.post(
                API_URL,
                json=user_data,
                timeout=90
            )

        if response.status_code == 200:
            result = response.json()

            # Supports your API's {"response": {...}} format
            result = result.get("response", result)

            predicted_class = str(
                result.get("predicted_category", "")
            )

            st.subheader("Prediction Result")

            if predicted_class == "1":
                st.warning("⚠️ Predicted Status: Risk")
            elif predicted_class == "0":
                st.success("✅ Predicted Status: Healthy")
            else:
                st.info(
                    f"Predicted Category: {predicted_class}"
                )

            if "confidence" in result:
                st.metric(
                    "Final Result",
                    f"{result['confidence'] * 100:.2f}%"
                )

            probabilities = result.get(
                "class_probabilities", {}
            )

            if probabilities:
                st.subheader("Class Probabilities")

                for label, probability in probabilities.items():
                    name = {
                        "0": "Healthy",
                        "1": "Risk"
                    }.get(str(label), str(label))

                    st.write(
                        f"{name}: {float(probability) * 100:.2f}%"
                    )
                    st.progress(
                        min(max(float(probability), 0.0), 1.0)
                    )

            st.caption(
                "This is a machine-learning prediction, "
                "not a medical diagnosis."
            )

        else:
            st.error(
                f"API Error: {response.status_code}"
            )
            st.code(response.text)

    except requests.exceptions.ConnectionError:
        st.error(
            "Cannot connect to FastAPI. Start your backend "
            "before requesting a prediction."
        )

    except requests.exceptions.Timeout:
        st.error("The API request timed out. Please try again.")

    except (ValueError, requests.exceptions.RequestException) as e:
        st.error(f"An error occurred: {e}")