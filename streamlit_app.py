import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from traffic_analyzer import get_statistics
from attack_detector import detect_attacks
from graph_generator import generate_protocol_graph
from ml_model import predict_traffic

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
        st.metric(
            label="Total Packets",
            value=stats.get('total_packets', 0),
            delta=stats.get('packets_delta', 0)
        )
    
    with col2:
        st.metric(
            label="Network Protocols",
            value=stats.get('protocols', 0)
        )
    
    with col3:
        st.metric(
            label="Active Connections",
            value=stats.get('active_connections', 0)
        )
    
    st.markdown("---")
    
    # AI Prediction
    st.subheader("🤖 AI Traffic Prediction")
    ai_prediction = predict_traffic()
    
    if ai_prediction:
        col_pred1, col_pred2 = st.columns(2)
        with col_pred1:
            st.info(f"**Prediction Status:** {ai_prediction.get('status', 'Normal')}")
        with col_pred2:
            confidence = ai_prediction.get('confidence', 0)
            st.info(f"**Confidence:** {confidence}%")
    else:
        st.warning("No prediction data available")
    
    st.markdown("---")
    
    # Protocol Distribution Graph
    st.subheader("📊 Protocol Distribution")
    try:
        generate_protocol_graph()
        fig = plt.gcf()
        st.pyplot(fig)
    except Exception as e:
        st.error(f"Error generating graph: {e}")

# Alerts Page
elif page == "Alerts":
    st.title("🚨 Security Alerts")
    st.markdown("---")
    
    attacks = detect_attacks()
    
    if attacks:
        st.warning(f"⚠️ **{len(attacks)} Potential Attack(s) Detected**")
        
        # Display attacks in a table
        attack_df = pd.DataFrame(attacks)
        st.dataframe(attack_df, use_container_width=True)
        
        # Detailed view
        st.subheader("Alert Details")
        for idx, attack in enumerate(attacks, 1):
            with st.expander(f"Attack #{idx}: {attack.get('type', 'Unknown')}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Severity:** {attack.get('severity', 'Unknown')}")
                    st.write(f"**Type:** {attack.get('type', 'Unknown')}")
                with col2:
                    st.write(f"**Source IP:** {attack.get('source_ip', 'Unknown')}")
                    st.write(f"**Timestamp:** {attack.get('timestamp', 'Unknown')}")
    else:
        st.success("✅ No attacks detected. Network is secure!")

# Statistics Page
elif page == "Statistics":
    st.title("📈 Traffic Statistics")
    st.markdown("---")
    
    stats = get_statistics()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Network Overview")
        for key, value in stats.items():
            st.write(f"**{key.replace('_', ' ').title()}:** {value}")
    
    with col2:
        st.subheader("Traffic Summary")
        # Create a simple bar chart
        if isinstance(stats, dict) and stats:
            chart_data = pd.DataFrame({
                'Metric': list(stats.keys())[:5],
                'Value': list(stats.values())[:5]
            })
            st.bar_chart(chart_data.set_index('Metric'))

if __name__ == "__main__":
    st.sidebar.markdown("---")
    st.sidebar.info("AI-Based Network Monitoring and Intrusion Detection System")
