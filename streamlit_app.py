#######################
# Import libraries
import streamlit as st
import pandas as pd
import plotly.express as px

#######################
# Page configuration
st.set_page_config(
    page_title="Sebastian Ramos Fire Incidents Dashboard",
    page_icon="🚒",
    layout="wide",
    initial_sidebar_state="expanded"
)

#######################
# Load data and prepare dates
df = pd.read_csv('notable_incidents_analysis.csv')

# Extract incident type and description
df[['incident_type', 'incident_description']] = df['incident_type_desc'].str.extract(r'(\d+\w*)\s*-\s*(.+)')

#######################
# Sidebar
with st.sidebar:
    st.title('🚒 Sebastian Ramos Fire Incidents Dashboard')
    
    # Incident type selector
    incident_types = ['All'] + sorted(df['incident_type'].unique().tolist())
    selected_type = st.selectbox('Select Incident Type', incident_types)

# Filter data based on selection
if selected_type != 'All':
    filtered_df = df[df['incident_type'] == selected_type]
else:
    filtered_df = df

#######################
# Dashboard Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### Top Incident Types")
    incident_counts = filtered_df['incident_type_desc'].value_counts().reset_index()
    incident_counts.columns = ['Incident Type', 'Count']
    
    fig1 = px.bar(
        data_frame=incident_counts,
        x='Count',
        y='Incident Type',
        orientation='h',
        title="Incident Types Distribution"
    )
    fig1.update_layout(height=500)
    st.plotly_chart(fig1, use_container_width=True)

    # Summary metrics
    st.metric("Total Incidents", len(filtered_df))
    st.metric("Unique Incident Types", len(filtered_df['incident_type'].unique()))

with col2:
    # Actions taken analysis
    action_counts = filtered_df['analysis_summary'].str.extract(r"'action_taken2_desc' was '(.+?)'").dropna()
    if not action_counts.empty:
        st.markdown("### Common Actions Taken")
        action_data = action_counts[0].value_counts().reset_index()
        action_data.columns = ['Action', 'Count']
        
        fig2 = px.pie(
            data_frame=action_data,
            values='Count',
            names='Action',
            title="Actions Taken Distribution"
        )
        st.plotly_chart(fig2, use_container_width=True)

#######################
# About section
st.markdown("### About This Dashboard")
st.write("""
- This dashboard analyzes fire incidents and emergency responses
- Use the sidebar to filter by incident type
- View distribution of incident types and common actions taken
- Data source: Notable Fire Incidents Analysis
""")
