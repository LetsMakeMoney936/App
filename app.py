import streamlit as st

# Setup page configuration
st.set_page_config(page_title="RV Master Diagnostics", page_icon="🚌", layout="centered")

# App Header
st.title("🚌 RV Master Diagnostics")
st.caption("Faceless Technical Data Engine — Phone-Optimized Guide")

# Step 1: Rig Classification
st.header("1. Select Your Rig Classification")
rig_type = st.selectbox(
    "What type of recreational vehicle are you troubleshooting?",
    ["Select a rig type...", "Luxury Class A Diesel Pusher (Foretravel, Prevost, Newell)", "Standard Class A/B/C Motorhome", "Travel Trailer / Fifth Wheel"]
)

if rig_type != "Select a rig type...":
    st.write(f"**Selected:** {rig_type}")
    
    # Step 2: System Component Selection
    st.header("2. Core Systems & Integrated Products")
    st.info("Based on thousands of community complaints, choose the system showing faults:")
    
    if "Luxury Class A" in rig_type:
        system = st.selectbox("Select Component/Module:", ["Select a system...", "Silverleaf Total Coach Control Module", "HWH Air Leveling / Hydraulic Slides", "Onan Diesel Generator Telemetry"])
    elif "Standard Class A/B/C" in rig_type:
        system = st.selectbox("Select Component/Module:", ["Select a system...", "Dometic/Lipman Climate Control Multiplex", "Schwintek Slide-Out Controllers", "Inverter/Converter Charging Bench"])
    else:
        system = st.selectbox("Select Component/Module:", ["Select a system...", "12V DC Ground Node / Battery Disconnect", "Lippert Through-Frame Slide Actuator", "Suburban/Atwood LP Water Heater Ignition"])

    # Step 3: Interactive Diagnostic Tree
    if system != "Select a system...":
        st.header(f"3. Binary Troubleshooting Tree: {system}")
        
        # State tracking for choices using session state
        if 'step' not in st.session_state or st.session_state.get('last_system') != system:
            st.session_state.step = 1
            st.session_state.last_system = system

        # Troubleshooting logic based on selected system
        if "Silverleaf" in system:
            st.markdown("### **Symptom:** Total Coach screen is blank or communication network link error (TM102/VMS missing).")
            
            q1 = st.radio("Is the 12V DC house battery disconnect switch currently engaged and supplying over 11.8V to the chassis panel?", ["Select...", "Yes", "No"], key="sl_q1")
            
            if q1 == "No":
                st.error("❌ **Action Required:** Turn on main house disconnect or charge battery banks. Silverleaf network modules will drop communication completely below 11.5V.")
            elif q1 == "Yes":
                q2 = st.radio("Locate the TM102 network module. Is the green status LED blinking rhythmically?", ["Select...", "Yes", "No"], key="sl_q2")
                if q2 == "No":
                    st.error("❌ **Action Required:** Perform hard system power reset. Cycle the 12V master fuse for the Silverleaf logic board. If LED stays unlit, check for a blown 5A inline bus fuse or broken RV-C network CAN wires.")
                elif q2 == "Yes":
                    st.success("✅ **Diagnostic:** The module logic board is healthy and communicating. The blank screen indicates a localized display video cable fault or a failed LCD backlight assembly.")

        elif "HWH Air Leveling" in system or "Lippert" in system or "Schwintek" in system:
            st.markdown("### **Symptom:** Slide-out/leveling mechanism unresponsive or drifting under load.")
            q1 = st.radio("Is the transmission completely in Park/Neutral with the parking brake fully set?", ["Select...", "Yes", "No"], key="mech_q1")
            if q1 == "No":
                st.error("❌ **Action Required:** Engage the parking brake completely. Safety interlocks prevent 12V/hydraulic fluid distribution to slide-out relays if the park brake sensor loop is open.")
            elif q1 == "Yes":
                q2 = st.radio("Do you hear the high-amp hydraulic pump or electric motor straining/clicking when clicking the switch?", ["Select...", "Yes", "No"], key="mech_q2")
                if q2 == "No":
                    st.error("❌ **Action Required:** Check physical safety locks. If clear, check the 100A/150A high-amp manual reset circuit breaker located near the house battery bank.")
                elif q2 == "Yes":
                    st.error("❌ **Action Required:** Low voltage under high amp draw or low fluid level. Keep the main diesel/gas engine idling to provide optimal alternator output (13.8V+) while executing leveling commands.")

        else:
            st.markdown("### **Symptom:** General Auxiliary Component Failures.")
            q1 = st.radio("Does the component operate normally when connected to 30A/50A shore power but fails when operating strictly on house batteries?", ["Select...", "Yes", "No"], key="gen_q1")
            if q1 == "Yes":
                st.error("❌ **Action Required:** Failed inverter transfer switch or deep-cycle battery cells dropping voltage under minor loads. Test individual battery cells using a digital multimeter.")
            elif q1 == "No":
                st.info("👉 Check the component-level control board for specific blown ATC blade fuses or look for corroded frame ground lugs beneath the chassis frame.")

st.divider()
st.caption("Maximize this data by saving this file script to host your own faceless premium subscription toolkit.")
