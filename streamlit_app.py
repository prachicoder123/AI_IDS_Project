import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# Try to import backend modules, handle import errors gracefully
try:
    from traffic_analyzer import get_statistics
    from attack_detector import detect_attacks
    from graph_generator import generate_protocol_graph
    from ml_model import predict_traffic
except ImportError as e:
    st.error(f"Error importing backend modules: {e}")
    st.info("Make sure all required modules are in the repository root.")

# Page configuration
st.set_page_config(
    page_title="AI IDS Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .error-box {
        background-color: #ffe5e5;
        padding: 15px;
        border-radius: 5px;
        color: #d32f2f;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🛡️ AI IDS Dashboard")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Alerts", "Statistics"]
)

# Dashboard Page
if page == "Dashboard":
    st.title("Network Monitoring Dashboard")
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    # Get statistics
    stats = get_statistics()
    
    with col1:
        total_packets = stats.get('total_packets', 0)
        st.metric(
            label="Total Packets",
            value=total_packets
        )
    
    with col2:
        protocol_count = len(stats.get('protocol_count', {}))
        st.metric(
            label="Network Protocols",
            value=protocol_count
        )
    
    with col3:
        top_sources = len(stats.get('top_sources', {}))
        st.metric(
            label="Top Sources",
            value=top_sources
        )
    
    st.markdown("---")
    
    # AI Prediction
    st.subheader("🤖 AI Traffic Prediction")
    try:
        ai_prediction = predict_traffic()
        
        if ai_prediction:
            # predict_traffic returns a string, display it directly
            if "Suspicious" in str(ai_prediction) or "Flood" in str(ai_prediction):
                st.warning(f"⚠️ **Status:** {ai_prediction}")
            elif "Error" in str(ai_prediction) or "not found" in str(ai_prediction):
                st.info(f"ℹ️ **Status:** {ai_prediction}")
            else:
                st.success(f"✅ **Status:** {ai_prediction}")
        else:
            st.info("No prediction data available")
    except Exception as e:
        st.error(f"Error in AI prediction: {str(e)}")
        st.info("Ensure data/traffic.csv exists with proper format.")
    
    st.markdown("---")
    
    # Display Statistics
    st.subheader("📊 Traffic Statistics")
    
    col_stats1, col_stats2 = st.columns(2)
    
    with col_stats1:
        st.write("**Protocol Distribution:**")
        protocol_count = stats.get('protocol_count', {})
        if protocol_count:
            st.write(protocol_count)
        else:
            st.info("No protocol data available")
    
    with col_stats2:
        st.write("**Top Source IPs:**")
        top_sources = stats.get('top_sources', {})
        if top_sources:
            st.write(top_sources)
        else:
            st.info("No source IP data available")
    
    # Protocol Distribution Graph
    st.subheader("📈 Protocol Distribution Visualization")
    try:
        generate_protocol_graph()
        fig = plt.gcf()
        if fig:
            st.pyplot(fig)
    except FileNotFoundError:
        st.warning("⚠️ Graph generation requires data/traffic.csv file")
    except Exception as e:
        st.warning(f"Graph generation skipped: {str(e)}")

# Alerts Page
elif page == "Alerts":
    st.title("🚨 Security Alerts")
    st.markdown("---")
    
    try:
        attacks = detect_attacks()
        
        if attacks and len(attacks) > 0:
            st.warning(f"⚠️ **{len(attacks)} Alert(s) Detected**")
            
            # Display alerts as a list
            st.subheader("Alert Details")
            for idx, alert in enumerate(attacks, 1):
                st.write(f"{idx}. {alert}")
        else:
            st.success("✅ No attacks detected. Network is secure!")
            
    except FileNotFoundError:
        st.info("ℹ️ No data file found. Alerts require data/traffic.csv with attack patterns.")
    except Exception as e:
        st.error(f"Error detecting attacks: {str(e)}")

# Statistics Page
elif page == "Statistics":
    st.title("📈 Traffic Statistics")
    st.markdown("---")
    
    try:
        stats = get_statistics()
        
        if stats and stats.get('total_packets', 0) > 0:
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Network Overview")
                st.metric("Total Packets", stats.get('total_packets', 0))
                st.metric("Unique Protocols", len(stats.get('protocol_count', {})))
                st.metric("Unique Sources", len(stats.get('top_sources', {})))
                st.metric("Unique Destinations", len(stats.get('top_destinations', {})))
            
            with col2:
                st.subheader("Top Protocols")
                protocol_data = stats.get('protocol_count', {})
                if protocol_data:
                    df_protocols = pd.DataFrame(list(protocol_data.items()), columns=['Protocol', 'Count'])
                    st.bar_chart(df_protocols.set_index('Protocol'))
                else:
                    st.info("No protocol data available")
            
            st.markdown("---")
            
            st.subheader("Top Source IPs")
            top_sources = stats.get('top_sources', {})
            if top_sources:
                df_sources = pd.DataFrame(list(top_sources.items()), columns=['Source IP', 'Packets'])
                st.dataframe(df_sources, use_container_width=True)
            else:
                st.info("No source IP data available")
            
            st.markdown("---")
            
            st.subheader("Top Destination IPs")
            top_dests = stats.get('top_destinations', {})
            if top_dests:
                df_dests = pd.DataFrame(list(top_dests.items()), columns=['Destination IP', 'Packets'])
                st.dataframe(df_dests, use_container_width=True)
            else:
                st.info("No destination IP data available")
        else:
            st.info("ℹ️ No traffic statistics available. Please ensure data/traffic.csv exists.")
            
    except Exception as e:
        st.error(f"Error loading statistics: {str(e)}")

# Footer
st.sidebar.markdown("---")
st.sidebar.info("""
    🛡️ **AI-Based IDS**
    
    Network Monitoring and Intrusion Detection System
    
    **Data Location:** `data/traffic.csv`
""")

# Add helpful information
with st.sidebar.expander("ℹ️ About This App"):
    st.markdown("""
    ### Features
    - 📊 Real-time traffic monitoring
    - 🤖 AI-based attack detection
    - 🚨 Security alerts
    - 📈 Traffic statistics
    
    ### Data Requirements
    Place a CSV file at `data/traffic.csv` with columns:
    - `packet_length`
    - `protocol`
    - `source_ip`
    - `destination_ip`
    
    ### Status
    - ✅ = Normal traffic
    - ⚠️ = Suspicious activity
    - ❌ = Data file missing
    """)
