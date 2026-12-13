    <div class="validation-box-title">Please complete all required fields before continuing</div>
    <p class="validation-box-text">Missing or invalid fields: {missing_str}</p>
</div>
""",
            unsafe_allow_html=True,
        )

    # Active Step Form Card (Only current step is rendered)
    with st.container(border=True):
        step_columns = active_step_meta["columns"]
        grid_cols = st.columns(3, gap="medium")

        for idx, column in enumerate(step_columns):
            with grid_cols[idx % 3]:
                render_field_input(column)

        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)

        # Navigation Controls
        if current_step == 1:
            _, spacer_mid, nav_right = st.columns([1, 2, 1])
            with nav_right:
                if st.button("Next →", type="primary", use_container_width=True):
                    errors = validate_columns(step_columns)
                    if errors:
                        st.session_state.validation_errors = errors
                    else:
                        st.session_state.validation_errors = []
                        st.session_state.current_step = 2
                    st.rerun()

        elif current_step == 2:
            nav_left, spacer_mid, nav_right = st.columns([1, 2, 1])
            with nav_left:
                if st.button("← Previous", type="secondary", use_container_width=True):
                    st.session_state.validation_errors = []
                    st.session_state.current_step = 1
                    st.rerun()
            with nav_right:
                if st.button("Next →", type="primary", use_container_width=True):
                    errors = validate_columns(step_columns)
                    if errors:
                        st.session_state.validation_errors = errors
                    else:
                        st.session_state.validation_errors = []
                        st.session_state.current_step = 3
                    st.rerun()

        elif current_step == 3:
            nav_left, spacer_mid, nav_right = st.columns([1, 1.6, 1.4])
            with nav_left:
                if st.button("← Previous", type="secondary", use_container_width=True):
                    st.session_state.validation_errors = []
                    st.session_state.current_step = 2
                    st.rerun()
            with nav_right:
                if st.button("Predict Performance", type="primary", use_container_width=True):
                    all_errors = validate_columns(input_columns)
                    if all_errors:
                        st.session_state.validation_errors = all_errors
                        st.rerun()
                    else:
                        try:
                            ordered_values = [
                                st.session_state.form_data[col]
                                for col in input_columns
                            ]
                            marks, status = predict_student(ordered_values)
                            st.session_state.validation_errors = []
                            st.session_state.prediction_result = {
                                "marks": marks,
                                "status": status,
                            }
                            st.session_state.show_results = True
                            st.rerun()
                        except Exception as exc:
                            st.error(f"Unable to generate prediction: {exc}")

# --------------------------------
# 9. Clean Footer
# --------------------------------

st.markdown(
    """
<div class="app-footer">
    EduMetric • Student Academic Performance Prediction System
</div>
""",
    unsafe_allow_html=True,
)
